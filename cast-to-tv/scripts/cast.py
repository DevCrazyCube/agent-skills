#!/usr/bin/env python3
"""Cast a local video file to a Chromecast, with optional subtitles. Python standard library only.

  cast.py find                                    list the Chromecasts on this network (address, name, model)
  cast.py play CHROMECAST_IP VIDEO.mp4 [--subs SUBS.vtt] [--lang en-US] [--start SECONDS]
                                       [--port 8010] [--fifo PATH] [--paused] [--clock]

play serves the file over HTTP from this machine and tells the Chromecast's default media receiver to load it.
The Chromecast plays the file itself, so nothing is re-encoded and seeking works. The file must already be
something a Chromecast plays: MP4 with H.264 video and AAC audio; subtitles as WebVTT.

It keeps running while the film plays (it is the file server). Control it by writing to the FIFO:
  echo pause > FIFO      echo play > FIFO      echo 'seek 600' > FIFO      echo 'vol 0.5' > FIFO      echo stop > FIFO

To keep something else in step with the TV: --paused loads the film and waits for 'play', and --clock prints the
TV's own position twice a second as 'clock <unix time> <state> <position>'.
"""
import argparse, json, os, re, socket, ssl, struct, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FILES = {}  # url path -> (file path, content type)


class Handler(BaseHTTPRequestHandler):
    """Serves FILES with Range support and the CORS headers a Chromecast asks for."""
    protocol_version = 'HTTP/1.1'

    def log_message(self, *a):
        pass

    def do_OPTIONS(self):
        self.send_response(200)
        self.cors()
        self.send_header('Content-Length', '0')
        self.end_headers()

    def cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Range, Content-Type')
        self.send_header('Access-Control-Expose-Headers', 'Content-Range, Content-Length, Accept-Ranges')

    def do_HEAD(self):
        self.serve(False)

    def do_GET(self):
        self.serve(True)

    def serve(self, body):
        ent = FILES.get(self.path.split('?')[0])
        if not ent:
            self.send_error(404)
            return
        path, ctype = ent
        size = os.path.getsize(path)
        start, end = 0, size - 1
        rng = self.headers.get('Range')
        if rng and rng.startswith('bytes='):
            a, _, b = rng[6:].split(',')[0].partition('-')
            if a:
                start = int(a)
                if b:
                    end = min(int(b), size - 1)
            elif b:
                start = max(0, size - int(b))
            if start > end:
                self.send_response(416)
                self.send_header('Content-Range', 'bytes */%d' % size)
                self.send_header('Content-Length', '0')
                self.end_headers()
                return
            self.send_response(206)
            self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        else:
            self.send_response(200)
        self.cors()
        self.send_header('Content-Type', ctype)
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Length', str(end - start + 1))
        self.end_headers()
        if not body:
            return
        try:
            with open(path, 'rb') as f:
                f.seek(start)
                left = end - start + 1
                while left > 0:
                    chunk = f.read(min(1 << 18, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass


# --- the Cast v2 wire format: a length-prefixed protobuf CastMessage carrying JSON ---

def varint(n):
    out = b''
    while True:
        b = n & 0x7f
        n >>= 7
        out += bytes([b | (0x80 if n else 0)])
        if not n:
            return out


def enc(src, dst, ns, payload):
    def s(tag, v):
        v = v.encode()
        return bytes([tag]) + varint(len(v)) + v
    m = b'\x08\x00' + s(0x12, src) + s(0x1a, dst) + s(0x22, ns) + b'\x28\x00' + s(0x32, json.dumps(payload))
    return struct.pack('>I', len(m)) + m


def dec(buf):
    """Returns (source, namespace, payload) of one CastMessage body (without the 4-byte length)."""
    i, f = 0, {}
    while i < len(buf):
        tag = buf[i]; i += 1
        num, wt = tag >> 3, tag & 7
        n = shift = 0
        while True:
            b = buf[i]; i += 1
            n |= (b & 0x7f) << shift; shift += 7
            if not b & 0x80:
                break
        if wt == 2:
            f[num] = buf[i:i + n]; i += n
        else:
            f[num] = n
    return f.get(2, b'').decode(), f.get(4, b'').decode(), json.loads(f.get(6, b'{}').decode() or '{}')


NS_CONN = 'urn:x-cast:com.google.cast.tp.connection'
NS_HB = 'urn:x-cast:com.google.cast.tp.heartbeat'
NS_RCV = 'urn:x-cast:com.google.cast.receiver'
NS_MEDIA = 'urn:x-cast:com.google.cast.media'
APP = 'CC1AD845'  # the default media receiver

state = {'rid': 0, 'transport': None, 'session': None, 'msid': None, 'loaded': False}
lock = threading.Lock()
sock = None


def send(dst, ns, payload):
    with lock:
        if 'requestId' in payload:
            state['rid'] += 1
            payload['requestId'] = state['rid']
        sock.sendall(enc('sender-0', dst, ns, payload))


def recvn(n):
    b = b''
    while len(b) < n:
        c = sock.recv(n - len(b))
        if not c:
            raise ConnectionError('closed')
        b += c
    return b


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def local_ip(toward):
    """This machine's address on the route toward another address. A UDP connect sends nothing."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((toward, 9))
        return s.getsockname()[0]
    finally:
        s.close()


def load(base, video, subs, lang, start, autoplay=True):
    media = {'contentId': base + '/movie.mp4', 'streamType': 'BUFFERED', 'contentType': 'video/mp4',
             'metadata': {'metadataType': 0, 'title': os.path.basename(video)}}
    msg = {'type': 'LOAD', 'requestId': 0, 'sessionId': state['session'], 'autoplay': autoplay, 'currentTime': start,
           'media': media}
    if subs:
        msg['activeTrackIds'] = [1]
        media['tracks'] = [{'trackId': 1, 'type': 'TEXT', 'subtype': 'SUBTITLES',
                            'trackContentId': base + '/subs.vtt', 'trackContentType': 'text/vtt',
                            'language': lang, 'name': 'Subtitles'}]
        media['textTrackStyle'] = {'backgroundColor': '#00000000', 'foregroundColor': '#FFFFFFFF',
                                   'edgeType': 'OUTLINE', 'edgeColor': '#000000FF', 'fontScale': 1.0,
                                   'fontFamily': 'sans-serif'}
    send(state['transport'], NS_MEDIA, msg)


def control(fifo):
    while True:
        with open(fifo) as f:
            for line in f:
                p = line.split()
                if not p:
                    continue
                c = p[0].lower()
                log('cmd', line.strip())
                try:
                    if c == 'vol':
                        send('receiver-0', NS_RCV,
                             {'type': 'SET_VOLUME', 'requestId': 0, 'volume': {'level': float(p[1])}})
                    elif c == 'stop':
                        send('receiver-0', NS_RCV, {'type': 'STOP', 'requestId': 0, 'sessionId': state['session']})
                        time.sleep(1)
                        os._exit(0)
                    elif state['msid'] is not None:
                        m = {'requestId': 0, 'mediaSessionId': state['msid']}
                        if c == 'seek':
                            m.update(type='SEEK', currentTime=float(p[1]))
                        elif c in ('pause', 'play'):
                            m['type'] = c.upper()
                        else:
                            continue
                        send(state['transport'], NS_MEDIA, m)
                except Exception as e:
                    log('cmd error', e)


def ping():
    while True:
        time.sleep(5)
        send('receiver-0', NS_HB, {'type': 'PING'})


def ask_clock():
    while True:
        time.sleep(0.5)
        if state['msid'] is not None:
            send(state['transport'], NS_MEDIA, {'type': 'GET_STATUS', 'requestId': 0})


def play(a):
    global sock
    for f in (a.video, a.subs):
        if f and not os.path.isfile(f):
            sys.exit('no such file: %s' % f)
    FILES['/movie.mp4'] = (a.video, 'video/mp4')
    if a.subs:
        FILES['/subs.vtt'] = (a.subs, 'text/vtt')
    fifo = a.fifo or os.path.join(os.environ.get('XDG_RUNTIME_DIR') or '/tmp', 'cast-to-tv.ctl')
    if not os.path.exists(fifo):
        os.mkfifo(fifo)
    base = 'http://%s:%d' % (local_ip(a.chromecast_ip), a.port)
    srv = ThreadingHTTPServer(('0.0.0.0', a.port), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    log('serving', base, '| control:', fifo)

    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)  # a Chromecast presents a self-signed certificate
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    sock = ctx.wrap_socket(socket.create_connection((a.chromecast_ip, 8009), timeout=10))
    sock.settimeout(None)
    send('receiver-0', NS_CONN, {'type': 'CONNECT'})
    send('receiver-0', NS_RCV, {'type': 'LAUNCH', 'requestId': 0, 'appId': APP})
    threading.Thread(target=ping, daemon=True).start()
    threading.Thread(target=control, args=(fifo,), daemon=True).start()
    if a.clock:
        threading.Thread(target=ask_clock, daemon=True).start()

    last = None
    while True:
        n = struct.unpack('>I', recvn(4))[0]
        src, ns, p = dec(recvn(n))
        t = p.get('type')
        if t == 'PING':
            send(src, NS_HB, {'type': 'PONG'})
        elif t == 'RECEIVER_STATUS':
            apps = p.get('status', {}).get('applications', [])
            app = next((x for x in apps if x.get('appId') == APP), None)
            if app and not state['loaded']:
                state.update(transport=app['transportId'], session=app['sessionId'], loaded=True)
                send(app['transportId'], NS_CONN, {'type': 'CONNECT'})
                load(base, a.video, a.subs, a.lang, a.start, not a.paused)
                log('LOAD sent')
            elif state['loaded'] and not app:
                log('receiver app gone, exiting')
                break
        elif t == 'MEDIA_STATUS':
            for s in p.get('status', []):
                state['msid'] = s.get('mediaSessionId')
                cur = (s.get('playerState'), s.get('idleReason'), s.get('activeTrackIds'))
                if cur != last:
                    log('state', cur, 'pos', s.get('currentTime'))
                    last = cur
                if a.clock:
                    print('clock %.2f %s %s' % (time.time(), s.get('playerState'), s.get('currentTime')), flush=True)
        elif t in ('LOAD_FAILED', 'LOAD_CANCELLED', 'INVALID_REQUEST', 'LAUNCH_ERROR', 'CLOSE'):
            log(t, p)


def find(a):
    """Ask the network (mDNS) for _googlecast._tcp and print address, friendly name and model."""
    me = local_ip('192.0.2.1')
    q = (b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00'
         b'\x0b_googlecast\x04_tcp\x05local\x00' b'\x00\x0c\x00\x01')
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('', 5353))
    s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(me))
    s.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, socket.inet_aton('224.0.0.251') + socket.inet_aton(me))
    s.settimeout(1)
    seen, end, last = {}, time.time() + a.seconds, 0
    while time.time() < end:
        if time.time() - last > 2:
            s.sendto(q, ('224.0.0.251', 5353))
            last = time.time()
        try:
            d, addr = s.recvfrom(9000)
        except socket.timeout:
            continue
        if b'_googlecast' in d:
            fn = re.search(rb'fn=([^\x00-\x1f]+)', d)
            md = re.search(rb'md=([^\x00-\x1f]+)', d)
            seen[addr[0]] = (fn.group(1).decode(errors='replace') if fn else '?',
                             md.group(1).decode(errors='replace') if md else '?')
    for ip, (name, model) in sorted(seen.items()):
        print('%s\t%s\t%s' % (ip, name, model))
    if not seen:
        sys.exit('no Chromecast answered on %s; is the TV on and on the same network?' % me)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    f = sub.add_parser('find', help='list the Chromecasts on this network')
    f.add_argument('--seconds', type=float, default=6, help='how long to listen (default 6)')
    f.set_defaults(fn=find)
    p = sub.add_parser('play', help='serve a file and play it on a Chromecast')
    p.add_argument('chromecast_ip')
    p.add_argument('video', help='MP4 with H.264 video and AAC audio')
    p.add_argument('--subs', help='WebVTT subtitle file')
    p.add_argument('--lang', default='en-US', help='subtitle language tag (default en-US)')
    p.add_argument('--start', type=float, default=0, help='start position in seconds')
    p.add_argument('--port', type=int, default=8010, help='port the file is served on (default 8010)')
    p.add_argument('--fifo', help='control FIFO (default $XDG_RUNTIME_DIR/cast-to-tv.ctl)')
    p.add_argument('--paused', action='store_true', help="load the film but wait for 'play' on the FIFO")
    p.add_argument('--clock', action='store_true', help="print the TV's own position twice a second")
    p.set_defaults(fn=play)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == '__main__':
    main()
