from flask import Flask, Response, jsonify
from flask_cors import CORS
import cv2
import json

app = Flask(__name__)
CORS(app)

camera_running = False

camera = cv2.VideoCapture(0)

events = [
    {"type":"person"},
    {"type":"vehicle"}
]


def generate_frames():

    global camera_running

    while True:

        if not camera_running:
            continue

        success, frame = camera.read()

        if not success:
            break

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route("/")
def home():
    return "Smart City Backend Running"


@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(),
    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route("/camera/start")
def start_camera():

    global camera_running
    camera_running = True

    return jsonify({"status":"camera started"})


@app.route("/camera/stop")
def stop_camera():

    global camera_running
    camera_running = False

    return jsonify({"status":"camera stopped"})


@app.route("/events")
def get_events():

    return jsonify(events)


if __name__ == "__main__":
    app.run(debug=True)