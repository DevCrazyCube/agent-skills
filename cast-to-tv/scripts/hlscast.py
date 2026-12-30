#!/usr/bin/env python3
"""Cast a film to a Chromecast while ffmpeg is still converting it into HLS segments.

  hlscast.py CHROMECAST_IP HLS_DIR DURATION_SECONDS [--subs SUBS.vtt] [--seg 6]

HLS_DIR holds seg00000.ts... and list.csv, written by ffmpeg's segment muxer with keyframes forced every --seg
seconds. A complete VOD playlist is written up front, so the TV knows the full length and can seek. A request for
a segment ffmpeg hasn't finished yet waits until it appears in list.csv. Uses cast.py from the cast-to-tv skill.
"""
import argparse, math, os, sys, time

sys.path.insert(0, os.path.expanduser('~/.agents/skills/cast-to-tv/scripts'))
import cast  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('ip')
ap.add_argument('dir')
ap.add_argument('duration', type=float)
ap.add_argument('--subs')
ap.add_argument('--seg', type=float, default=6.0)
ap.add_argument('--port', type=int, default=8010)
a = ap.parse_args()

d = os.path.abspath(a.dir)
n = math.ceil(a.duration / a.seg)
lines = ['#EXTM3U', '#EXT-X-VERSION:3', '#EXT-X-TARGETDURATION:%d' % math.ceil(a.seg + 1),
         '#EXT-X-MEDIA-SEQUENCE:0', '#EXT-X-PLAYLIST-TYPE:VOD']
for i in range(n):
    dur = a.seg if i < n - 1 else a.duration - a.seg * (n - 1)
    lines += ['#EXTINF:%.3f,' % dur, 'seg%05d.ts' % i]
lines.append('#EXT-X-ENDLIST')
pl = os.path.join(d, 'index.m3u8')
open(pl, 'w').write('\n'.join(lines) + '\n')


def done_segments():
    try:
        return {l.split(',')[0] for l in open(os.path.join(d, 'list.csv'))}
    except FileNotFoundError:
        return set()


orig_serve = cast.Handler.serve


def serve(self, body):
    p = self.path.split('?')[0]
    if p == '/index.m3u8':
        cast.FILES[p] = (pl, 'application/x-mpegurl')
    elif p.startswith('/seg') and p.endswith('.ts'):
        name = p[1:]
        t0 = time.time()
        while name not in done_segments() and time.time() - t0 < 300:
            time.sleep(0.5)
        if name in done_segments():
            cast.FILES[p] = (os.path.join(d, name), 'video/mp2t')
    return orig_serve(self, body)


cast.Handler.serve = serve


def load(base, video, subs, lang, start, autoplay=True):
    media = {'contentId': base + '/index.m3u8', 'streamType': 'BUFFERED', 'contentType': 'application/x-mpegurl',
             'hlsSegmentFormat': 'ts', 'hlsVideoSegmentFormat': 'mpeg2_ts',
             'metadata': {'metadataType': 0, 'title': os.path.basename(os.path.dirname(d))}}
    msg = {'type': 'LOAD', 'requestId': 0, 'sessionId': cast.state['session'], 'autoplay': autoplay,
           'currentTime': start, 'media': media}
    if subs:
        msg['activeTrackIds'] = [1]
        media['tracks'] = [{'trackId': 1, 'type': 'TEXT', 'subtype': 'SUBTITLES',
                            'trackContentId': base + '/subs.vtt', 'trackContentType': 'text/vtt',
                            'language': lang, 'name': 'Subtitles'}]
        media['textTrackStyle'] = {'backgroundColor': '#00000000', 'foregroundColor': '#FFFFFFFF',
                                   'edgeType': 'OUTLINE', 'edgeColor': '#000000FF', 'fontScale': 1.0,
                                   'fontFamily': 'sans-serif'}
    cast.log('LOAD hls', n, 'segments')
    cast.send(cast.state['transport'], cast.NS_MEDIA, msg)


cast.load = load
args = ['play', a.ip, pl, '--port', str(a.port)]
if a.subs:
    args += ['--subs', a.subs]
sys.argv = ['cast.py'] + args
cast.main()
