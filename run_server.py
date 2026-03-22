import tornado.ioloop
import tornado.web
import os
import pkg_resources

class MainHandler(tornado.web.RequestHandler):
    def get(self):
        index_html_path = pkg_resources.resource_filename(__name__, 'index.html')
        self.render(index_html_path)

class SpeedTestJSHandler(tornado.web.RequestHandler):
    def get(self):
        speedtest_js_path = pkg_resources.resource_filename(__name__, 'speedtest.js')
        self.render(speedtest_js_path)

class SpeedTestWorkerHandler(tornado.web.RequestHandler):
    def get(self):
        worker_js_path = pkg_resources.resource_filename(__name__, 'speedtest_worker.js')
        self.render(worker_js_path)

# Handler untuk melayani data download
class DownloadHandler(tornado.web.RequestHandler):
    def get(self):
        # Mengirimkan 10MB data untuk simulasi download
        self.set_header("Content-Type", "application/octet-stream")
        self.write("0" * 1024 * 1024 * 10)

class UploadHandler(tornado.web.RequestHandler):
    def post(self):
        self.write("Upload received")

    def get(self):
        self.write("Pong")

class GetIPHandler(tornado.web.RequestHandler):
    def get(self):
        user_ip = self.request.remote_ip
        self.write(user_ip)

class TelemetryHandler(tornado.web.RequestHandler):
    def post(self):
        self.write("id 12345")

def make_app():
    return tornado.web.Application([
        (r"/", MainHandler),
        (r"/speedtest.js", SpeedTestJSHandler),
        (r"/speedtest_worker.js", SpeedTestWorkerHandler),
        (r"/backend/garbage.php", DownloadHandler),  # Pastikan DownloadHandler telah didefinisikan sebelum ini
        (r"/backend/empty.php", UploadHandler),
        (r"/backend/getIP.php", GetIPHandler),
        (r"/results/telemetry.php", TelemetryHandler),
        (r"/assets/(.*)", tornado.web.StaticFileHandler, {"path": os.path.join(os.path.dirname(__file__), "assets")}),
    ])

if __name__ == "__main__":
    app = make_app()
    app.listen(8000)
    print("Server running on http://localhost:8000")
    tornado.ioloop.IOLoop.current().start()
