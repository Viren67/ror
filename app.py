from flask import Flask, render_template, request, redirect
from flask_socketio import SocketIO
import os
from poll_fetcher import start_polling

app = Flask(__name__)
socketio = SocketIO(app)
app.config['SECRET_KEY'] = 'secret!'

VOTES = {}
USERS = {}
OPTIONS = []

@app.route("/")
def index():
    return render_template("index.html", votes=VOTES, users=USERS, options=OPTIONS)

@app.route("/setup", methods=["GET", "POST"])
def setup():
    if request.method == "POST":
        os.environ["YOUTUBE_API_KEY"] = request.form["api_key"]
        os.environ["LIVE_CHAT_ID"] = request.form["chat_id"]
        os.environ["ALLOWED_VOTES"] = request.form["options"]
        global OPTIONS
        OPTIONS = [x.strip().upper() for x in request.form["options"].split(",")]
        for opt in OPTIONS:
            VOTES[opt] = 0
            USERS[opt] = []
        start_polling(VOTES, USERS, OPTIONS, socketio)
        return redirect("/")
    return render_template("setup.html")

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
