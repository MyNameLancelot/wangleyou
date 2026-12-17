from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.apk': 'application/vnd.android.package-archive'}
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def list_directory(self, path):
        self.send_error(404)
        return None

www = Path(__file__).resolve().parent / 'www'
server = ThreadingHTTPServer(('192.168.1.5', 8766), partial(Handler, directory=str(www)))
print('Serving installation and test website at http://192.168.1.5:8766', flush=True)
server.serve_forever()
