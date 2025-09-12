from gurtlib import Gurt

app = Gurt()

@app.route("/")
def index():
    return app.render("index.gurt")

app.init()