from flask_socketio import emit
from app.extensions import socketio


@socketio.on("connect")
def handle_connect():

    print("Client connected")

    emit("message", {
        "data": "Connected successfully"
    })


@socketio.on("disconnect")
def handle_disconnect():

    print("Client disconnected")