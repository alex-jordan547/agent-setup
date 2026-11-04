# filmserver.py: serve a film folder on a free local port (used by render.py, mix.py and finish.py).
import http.server, socketserver, threading, functools, socket, os
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve(folder):
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    h = functools.partial(Quiet, directory=os.path.abspath(folder))
    # a deep listen queue: six render workers booting at once open dozens of connections, and the default (5) resets them
    class Server(socketserver.ThreadingTCPServer): request_queue_size = 256; daemon_threads = True
    srv = Server(('127.0.0.1', port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}/', srv
