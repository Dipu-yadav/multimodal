from flask import Flask
from flask_cors import CORS
from routes.auth_routes import auth_bp
from routes.emotion_routes import emotion_bp
from routes.text_emotion_routes import text_emotion_bp
from routes.music_routes import music_bp
import os

app = Flask(__name__)

CORS(app, origins=[
    "http://localhost:5173", 
    "http://localhost:8080",                 # local dev
    "https://multimodal-eta.vercel.app"            # replace with your actual Vercel URL
])

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(emotion_bp, url_prefix="/api/emotion")
app.register_blueprint(text_emotion_bp, url_prefix="/api/text-emotion")
app.register_blueprint(music_bp, url_prefix="/api/music")

@app.route("/")
def home():
    return {"message": "Music Recommendation API Running 🚀"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)