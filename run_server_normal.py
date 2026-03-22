import tornado.ioloop
import tornado.web
import os

class MainHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("index.html")

class SpeedTestJSHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("speedtest.js")

class SpeedTestWorkerHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("speedtest_worker.js")

class DownloadHandler(tornado.web.RequestHandler):
    def get(self):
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
        (r"/speedtest_worker.js", SpeedTestWorkerHandler),  # Tambahkan rute untuk speedtest_worker.js
        (r"/backend/garbage.php", DownloadHandler),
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
