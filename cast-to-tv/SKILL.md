---
name: cast-to-tv
description: Play a local video file (a film, an episode, a render) on the TV through its Chromecast, with subtitles, without lag. Use when the owner says "stream this to the TV", "cast to my chromecast", "stream to woonkamer" (the living-room TV), "put this film on the TV with subs", or when a cast lags, buffers, shows no subtitles or never starts.
---

# Casting a video file to the TV

Let the Chromecast play the file itself: serve it from the laptop over HTTP and tell the Chromecast to load it.
Don't push a live stream at it. An agent began with VLC's Chromecast output on 2026-12-03 and again on
2026-12-12. VLC re-encodes the film live: the subtitles would not come on either time, and the second time it
lagged, could not seek, and the film started 23 minutes late. Each time the steps below were what finally played.

`scripts/cast.py` needs only Python. Nothing to install (`catt` and `pychromecast` are not on this machine, and
installing them needs the owner's OK).

## Steps

1. **Say the wait first, in one line.** An h264 film that isn't MP4 yet needs a copy made: a few minutes, about 12
   for a 7 GB film while the laptop is busy. An HEVC film plays about 20 s after step 4b starts. The owner asked why
   nothing was playing during a silent prep.
2. **Find the Chromecast** (address, name, model). Match the name the owner said.
   ```bash
   python3 ~/.agents/skills/cast-to-tv/scripts/cast.py find
   ```
3. **Look at the file.**
   ```bash
   ffprobe -v error -show_entries stream=index,codec_type,codec_name,profile,pix_fmt,channels:stream_tags=language,title -of compact FILE
   ```
   - Already MP4 with `h264` video and `aac` audio: skip step 4 for the video.
   - `h264` video in MKV, or AC-3/E-AC-3/DTS audio: make the copy in step 4. The video is copied as it is.
   - `hevc`, 10-bit (`yuv420p10le`) or AV1: only newer Chromecasts play these; the living-room one showed an HEVC
     film as sound over a black screen. Don't wait for a full re-encode: use step 4b and the film starts in about 20 s. Owner, 2026-12-12, during a
     one-hour re-encode: "why can you not convert faster bro i wanna watch it now".
4. **Make a Chromecast-ready copy.** Check the disk first (`df -h ~/Downloads`): the copy is as big as the film.
   ```bash
   mkdir -p ~/Downloads/cast-tmp && cd ~/Downloads/cast-tmp
   ffmpeg -v error -y -i FILE -map 0:s:0 subs.vtt          # a text subtitle track -> WebVTT (pick the index wanted)
   heavy ffmpeg -v error -stats -y -i FILE -map 0:v:0 -map 0:a:0 -c:v copy -c:a aac -ac 2 -b:a 192k -movflags +faststart movie.mp4
   ```
   A separate `.srt` converts the same way (`ffmpeg -i film.srt subs.vtt`). Picture subtitles (`hdmv_pgs_subtitle`,
   `dvd_subtitle`) cannot become WebVTT: look for an `.srt` next to the film or in its `Subs` folder, or ask the owner.
4b. **HEVC, 10-bit or AV1: convert into 6-second HLS pieces and cast while it converts.** The Woonkamer Chromecast
   (cast firmware 1.56, an older model) can't show HEVC. libx264 superfast runs about 2x real time, so it stays
   ahead of the TV; on 2026-12-12 the film started 20 s after the encode did, with subtitles, and seeking works up to
   what's converted. Make `subs.vtt` as in step 4 first and check the disk (the pieces of a 2 h film are several GB). This replaces step 5 (the same controls work).
   ```bash
   DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 FILE)
   mkdir -p ~/Downloads/cast-tmp/hls && cd ~/Downloads/cast-tmp/hls
   setsid nohup heavy ffmpeg -v error -stats -y -i FILE -map 0:v:0 -map 0:a:0 -c:v libx264 -preset superfast -crf 21 \
     -profile:v high -level 4.1 -pix_fmt yuv420p -force_key_frames 'expr:gte(t,n_forced*6)' -c:a aac -ac 2 -b:a 192k \
     -muxdelay 0 -muxpreload 0 -f segment -segment_time 6 -segment_format mpegts -segment_list list.csv \
     -segment_list_type csv seg%05d.ts > ../encode-hls.log 2>&1 &
   cd .. && setsid nohup python3 ~/.agents/skills/cast-to-tv/scripts/hlscast.py CHROMECAST_IP hls "$DUR" --subs subs.vtt > cast.log 2>&1 &
   ```
5. **Start the cast** in the background; it is the file server, so it runs for as long as the film does.
   ```bash
   cd ~/Downloads/cast-tmp && setsid nohup python3 ~/.agents/skills/cast-to-tv/scripts/cast.py play CHROMECAST_IP movie.mp4 --subs subs.vtt > cast.log 2>&1 &
   ```
6. **Check that it plays.** `cast.log` should reach `state ('PLAYING', ...` within about 10 s (`[1]` in that line means
   the subtitle track is on), and still say PLAYING 25 s later. PLAYING comes before the picture: on 2026-12-29 the TV was at
   least 10 s behind it. With `--clock` the log also shows whether the position really moves. You cannot see the TV: tell the owner the time of the first spoken line so they can
   confirm the subtitles show.
7. **Give the owner the controls**, in a `text` block. The TV remote and the Google Home app also work.
   ```text
   echo pause > $XDG_RUNTIME_DIR/cast-to-tv.ctl
   echo play > $XDG_RUNTIME_DIR/cast-to-tv.ctl
   echo 'seek 600' > $XDG_RUNTIME_DIR/cast-to-tv.ctl      (seconds: 600 is 10 minutes in)
   echo 'vol 0.5' > $XDG_RUNTIME_DIR/cast-to-tv.ctl
   echo stop > $XDG_RUNTIME_DIR/cast-to-tv.ctl
   ```
8. **Clean up.** Tell the owner the size and path of `~/Downloads/cast-tmp`, and delete it when they say the film is
   over, or before the next cast. The disk is nearly full; a forgotten copy is several GB.

## The TV in step with something else (a show on the laptop, a countdown)

Starting both at the same moment fails: the TV first has to load. What worked, within 0.3 s by the TV's own clock:

1. **Keep the film light:** about 4 Mbit/s (`-maxrate 4M -bufsize 4M`). The wifi to the TV measured 4 to 8 that evening, and a
   9 Mbit/s film fell behind. Put 10 to 15 s of black or a countdown in front, so the laptop has time to join.
2. **Load it paused:** `cast.py play CHROMECAST_IP movie.mp4 --paused --clock > cast.log`. Wait for `PAUSED` in the log, then
   about 9 s more for the buffer, then `echo play` to the FIFO.
3. **Follow the TV's clock, not your own.** `--clock` prints `clock <unix time> <state> <position>` twice a second. Once the
   position has moved for two seconds, the film's zero is `unix time - position`; start the laptop part from that. If it goes
   back to BUFFERING, wait for the next steady run.
4. Have a way out: no steady clock within 25 s means stop the TV and run the laptop part alone.
5. Ask the owner to look at both screens. The picture can still be a little behind the TV's clock, and only they can see that.

A cast interrupts whatever is on the TV, at the TV's own volume. Say so before a test, and before anything that starts by itself.

## Gotchas

- **Port 8010 only.** The laptop's firewall (ufw) drops incoming connections; one rule lets the Chromecast's address
  reach TCP 8010, which is the script's default. A cast on any other port loads and then sits in IDLE or BUFFERING
  for ever (2026-12-12). Check the rule: `grep -n 8010 /etc/ufw/user.rules`.
- **Loaded but never plays?** See whether the Chromecast is fetching: `ss -tn state established '( sport = :8010 )'`.
  No connection means the firewall, usually because the Chromecast got a new address. Agents cannot run sudo here;
  the owner runs `sudo ufw allow from CHROMECAST_IP to any port 8010 proto tcp`.
- **Port already in use** (`Address already in use`): an earlier cast is still serving. `echo stop` to its FIFO, or
  find it with `pgrep -af cast.py`. Stop only a cast you started, or one the owner tells you to stop.
- **Hardware encoding (VAAPI) fails in the agents' sandbox**; step 4b uses libx264. Never `pkill -f` a pattern
  that is also in your own command line: it kills your shell.
- **Stereo.** The copy downmixes surround to stereo AAC, which every Chromecast plays. Say so if the owner cares.
- **A busy laptop makes the copy slow**, not the playback: once it plays, the laptop only serves bytes. If a render
  is running, the copy still goes through `heavy`.
- **Subtitles out of sync?** Don't shift by the owner's guess: measure it. `heavy python3
  ~/.agents/skills/cast-to-tv/scripts/subsync.py FILM subs.vtt subs-sync.vtt` matches cue starts to speech in
  the audio and writes a shifted copy; one downloaded subtitle file measured 9.8 s early where the owner's guess
  was 3 s, then 5 s (2026-12-13). Trust it only if the five `top` offsets sit together (one peak) and score well above `at 0`. Then pause (the log line gives `pos`), stop, and `play` again with
  `--start POS-2 --subs subs-sync.vtt`. Strip ad cues ("osdb.link", "Ripped from") from downloaded files.
- **Subtitle language:** `--lang nl-NL` (or another tag) labels the track; it does not translate anything.

## Tests

`cd ~/.agents/skills/cast-to-tv && heavy python3 -m unittest discover -s tests` checks the file server (ranges, the
headers a Chromecast needs), the message framing and the load message. Nothing in the tests touches a Chromecast.
`hlscast.py` has no tests yet; it played a full film on 2026-12-12.
