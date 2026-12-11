from flask import Flask, Response, render_template
from flask_socketio import SocketIO
from flask_cors import CORS
import os
import cv2
import numpy as np
import base64
import time
import logging

# ✅ Initialize Flask App and SocketIO
app = Flask(__name__)
CORS(app)  # ✅ Allow CORS
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="gevent")

# ✅ Logger setup
logging.basicConfig(level=logging.INFO)

# ✅ Global frame variable to store latest frame
frame = None

# ✅ Route - Health Check
@app.route('/')
def index():
    return render_template("index.html", google_maps_api_key=os.getenv("GOOGLE_MAPS_API_KEY", ""))

# ✅ Route - Admin Feed HTML Page (optional)
@app.route('/admin_feed')
def admin_feed():
    return render_template('admin_feed.html')  # ✅ You need to create admin_feed.html

# ✅ WebSocket Listener - Receive Base64 frames from Flutter
@socketio.on('message')
def handle_stream(data):
    global frame
    try:
        # ✅ Decode base64 data
        decoded_data = base64.b64decode(data)
        np_data = np.frombuffer(decoded_data, np.uint8)
        img = cv2.imdecode(np_data, cv2.IMREAD_COLOR)

        if img is not None:
            frame = img
            logging.info("✅ Receiving stream from Flutter App...")
        else:
            logging.warning("⚠️ Received empty frame")

    except Exception as e:
        logging.error(f"❌ Error in handle_stream: {e}")

# ✅ Route - Video Feed (MJPEG Stream)
@app.route('/video_feed')
def video_feed():
    def generate():
        global frame
        while True:
            if frame is not None:
                # ✅ Encode frame as JPEG
                _, buffer = cv2.imencode('.jpg', frame)
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
            else:
                logging.info("⏳ Waiting for Flutter stream...")
            time.sleep(0.05)  # ✅ Prevent CPU overload

    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

# ✅ Run Flask Server
if __name__ == "__main__":
    logging.info("✅ Flask server starting on 0.0.0.0:5000")
    socketio.run(app, host="0.0.0.0", port=5000)
