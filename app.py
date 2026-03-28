import tornado.ioloop
import tornado.web
from db import engine, Base
from handlers import RegisterHandler, LoginHandler, ProfileHandler, SearchHandler

Base.metadata.create_all(bind=engine)

def make_app():
    return tornado.web.Application([
        (r"/register", RegisterHandler),
        (r"/login", LoginHandler),
        (r"/profile", ProfileHandler),
        (r"/search", SearchHandler),
    ])

if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("Server running on http://localhost:8888")
    tornado.ioloop.IOLoop.current().start()