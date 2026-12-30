#!/usr/bin/env python3
"""Tests for the parts of cast.py that need no Chromecast: the file server and the message framing.

  python3 -m unittest discover -s tests        (from the skill folder; standard library only)
"""
import ast, http.client, os, socket, ssl, struct, subprocess, sys, tempfile, threading, unittest
from http.server import ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, '..', 'scripts', 'cast.py')
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import cast  # noqa: E402


class FileServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.NamedTemporaryFile(suffix='.mp4', delete=False)
        cls.data = bytes(range(256)) * 40  # 10240 bytes
        cls.tmp.write(cls.data)
        cls.tmp.close()
        cast.FILES.clear()
        cast.FILES['/movie.mp4'] = (cls.tmp.name, 'video/mp4')
        cls.srv = ThreadingHTTPServer(('127.0.0.1', 0), cast.Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        os.unlink(cls.tmp.name)
        cast.FILES.clear()

    def get(self, path='/movie.mp4', headers=None, method='GET'):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=5)
        c.request(method, path, headers=headers or {})
        r = c.getresponse()
        body = r.read()
        c.close()
        return r, body

    def test_whole_file(self):
        r, body = self.get()
        self.assertEqual(r.status, 200)
        self.assertEqual(body, self.data)
        self.assertEqual(r.getheader('Content-Type'), 'video/mp4')
        self.assertEqual(r.getheader('Accept-Ranges'), 'bytes')
        self.assertEqual(r.getheader('Access-Control-Allow-Origin'), '*')

    def test_range(self):
        r, body = self.get(headers={'Range': 'bytes=100-199'})
        self.assertEqual(r.status, 206)
        self.assertEqual(body, self.data[100:200])
        self.assertEqual(r.getheader('Content-Range'), 'bytes 100-199/10240')

    def test_open_ended_range(self):
        r, body = self.get(headers={'Range': 'bytes=10000-'})
        self.assertEqual(r.status, 206)
        self.assertEqual(body, self.data[10000:])

    def test_suffix_range(self):
        # a player reads the end of an MP4 this way when the index sits at the end of the file
        r, body = self.get(headers={'Range': 'bytes=-240'})
        self.assertEqual(r.status, 206)
        self.assertEqual(body, self.data[-240:])

    def test_range_past_the_end(self):
        r, _ = self.get(headers={'Range': 'bytes=20000-'})
        self.assertEqual(r.status, 416)
        self.assertEqual(r.getheader('Content-Range'), 'bytes */10240')

    def test_head_has_length_and_no_body(self):
        r, body = self.get(method='HEAD')
        self.assertEqual(r.status, 200)
        self.assertEqual(r.getheader('Content-Length'), '10240')
        self.assertEqual(body, b'')

    def test_unknown_path(self):
        r, _ = self.get('/etc/passwd')
        self.assertEqual(r.status, 404)

    def test_query_string_is_ignored(self):
        r, body = self.get('/movie.mp4?x=1', headers={'Range': 'bytes=0-9'})
        self.assertEqual(r.status, 206)
        self.assertEqual(body, self.data[:10])


class Framing(unittest.TestCase):
    def test_round_trip(self):
        payload = {'type': 'LOAD', 'requestId': 7, 'media': {'contentId': 'http://10.0.0.2:8010/movie.mp4'}}
        raw = cast.enc('sender-0', 'receiver-0', cast.NS_MEDIA, payload)
        n = struct.unpack('>I', raw[:4])[0]
        self.assertEqual(n, len(raw) - 4)
        src, ns, got = cast.dec(raw[4:])
        self.assertEqual((src, ns, got), ('sender-0', cast.NS_MEDIA, payload))

    def test_long_payload_uses_a_multi_byte_length(self):
        payload = {'type': 'X', 'pad': 'a' * 5000}
        raw = cast.enc('sender-0', 'web-1', cast.NS_RCV, payload)
        self.assertEqual(cast.dec(raw[4:])[2], payload)

    def test_varint(self):
        self.assertEqual(cast.varint(0), b'\x00')
        self.assertEqual(cast.varint(127), b'\x7f')
        self.assertEqual(cast.varint(300), b'\xac\x02')


class Load(unittest.TestCase):
    def sent(self, *args):
        out, real = [], cast.send
        cast.send = lambda dst, ns, payload: out.append(payload)
        try:
            cast.load('http://10.0.0.2:8010', '/films/film.mp4', None, 'en-US', 0, *args)
        finally:
            cast.send = real
        return out[0]

    def test_plays_at_once_by_default(self):
        self.assertIs(self.sent()['autoplay'], True)

    def test_paused_waits_for_play(self):
        self.assertIs(self.sent(False)['autoplay'], False)

    def test_hlscast_takes_the_same_arguments(self):
        # hlscast.py puts its own load() in place of this one
        def args(name):
            with open(os.path.join(HERE, '..', 'scripts', name)) as f:
                fn = next(n for n in ast.parse(f.read()).body if isinstance(n, ast.FunctionDef) and n.name == 'load')
            return ast.dump(fn.args)
        self.assertEqual(args('cast.py'), args('hlscast.py'))


class FakeChromecast(unittest.TestCase):
    """Runs play() against a TLS server on this machine that answers like a Chromecast."""

    def test_paused_and_clock(self):
        with tempfile.TemporaryDirectory() as d:
            key, crt, film = (os.path.join(d, n) for n in ('k.pem', 'c.pem', 'film.mp4'))
            r = subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-keyout', key, '-out', crt,
                                '-days', '1', '-subj', '/CN=fake'], capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(film, 'wb') as f:
                f.write(b'x' * 100)
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.load_cert_chain(crt, key)
            srv = socket.create_server(('127.0.0.1', 0))
            srv.settimeout(15)
            seen = []

            def tv():
                c = ctx.wrap_socket(srv.accept()[0], server_side=True)
                c.settimeout(15)

                def need(n):
                    b = b''
                    while len(b) < n:
                        x = c.recv(n - len(b))
                        if not x:
                            raise ConnectionError
                        b += x
                    return b

                def answer(ns, p):
                    c.sendall(cast.enc('receiver-0', 'sender-0', ns, p))
                apps = [{'appId': cast.APP, 'transportId': 't', 'sessionId': 's'}]
                asked = 0
                while asked < 2:
                    p = cast.dec(need(struct.unpack('>I', need(4))[0]))[2]
                    seen.append(p)
                    if p['type'] == 'LAUNCH':
                        answer(cast.NS_RCV, {'type': 'RECEIVER_STATUS', 'status': {'applications': apps}})
                    if p['type'] in ('LOAD', 'GET_STATUS'):
                        asked += p['type'] == 'GET_STATUS'
                        answer(cast.NS_MEDIA, {'type': 'MEDIA_STATUS', 'status': [
                            {'mediaSessionId': 1, 'playerState': 'PAUSED', 'currentTime': 0}]})
                answer(cast.NS_RCV, {'type': 'RECEIVER_STATUS', 'status': {'applications': []}})
                try:
                    c.recv(1)
                except OSError:
                    pass
                c.close()
            t = threading.Thread(target=tv, daemon=True)
            t.start()
            code = ("import sys, cast, socket; real = socket.create_connection; "
                    "socket.create_connection = lambda a, **k: real(('127.0.0.1', %d), **k); "
                    "cast.main(sys.argv[1:])" % srv.getsockname()[1])
            r = subprocess.run([sys.executable, '-c', code, 'play', '127.0.0.1', film, '--port', '0', '--paused', '--clock',
                                '--fifo', os.path.join(d, 'ctl')], capture_output=True, text=True, timeout=30,
                               cwd=os.path.join(HERE, '..', 'scripts'))
            srv.close()
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIs(next(p for p in seen if p['type'] == 'LOAD')['autoplay'], False)
            self.assertRegex(r.stdout, r'(?m)^clock \d+\.\d\d PAUSED 0$')


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=20)

    def test_help(self):
        for args in (['--help'], ['play', '--help'], ['find', '--help']):
            r = self.run_cli(*args)
            self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('8010', self.run_cli('play', '--help').stdout)

    def test_missing_file_is_refused_before_anything_starts(self):
        r = self.run_cli('play', '127.0.0.1', '/nonexistent/film.mp4')
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('no such file', r.stderr)

    def test_local_ip(self):
        self.assertRegex(cast.local_ip('192.0.2.1'), r'^\d+\.\d+\.\d+\.\d+$')


if __name__ == '__main__':
    unittest.main()
