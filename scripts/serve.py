"""Static file server for local preview.

Avoids the stdlib `python3 -m http.server --directory X` CLI path entirely:
argparse builds that command's --directory default as os.getcwd() *eagerly*,
at add_argument() time, regardless of whether --directory is later passed
explicitly. In sandboxes where the getcwd() syscall itself is denied, that
eager call crashes the process before startup even reaches argument parsing.
This script never calls os.getcwd() anywhere, so it starts cleanly there.

Every response also gets Cache-Control: no-store, and Last-Modified/ETag
are stripped. During active editing, a normal reload (not just a hard
reload) in ANY browser — this session's preview or the user's own — must
always show the current file on disk, never a cached copy.
"""
import functools
import http.server

ROOT = "/Users/estrella/Desktop/estrella-portfolio"
PORT = 8793


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def send_header(self, keyword, value):
        # Strip validators that let browsers skip re-fetching on reload.
        if keyword in ("Last-Modified", "ETag"):
            return
        super().send_header(keyword, value)


handler = functools.partial(NoCacheHandler, directory=ROOT)
http.server.ThreadingHTTPServer(("", PORT), handler).serve_forever()
