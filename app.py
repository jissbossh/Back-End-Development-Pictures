from flask import Flask
from backend.routes import pictures_bp

app = Flask(__name__)
app.register_blueprint(pictures_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)