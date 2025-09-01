from flask import Flask
from backend.routes.api import api_bp
from backend.routes.monitoring import monitoring_bp
from backend.config.settings import DEBUG

app = Flask(__name__)
app.config['DEBUG'] = DEBUG

# Register blueprints
app.register_blueprint(api_bp, url_prefix='/api')
app.register_blueprint(monitoring_bp, url_prefix='/monitoring')

# Add these lines here (after app is defined)
import os
from flask import send_from_directory

# Path to the frontend directory (relative to backend/)
FRONTEND_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../frontend'))

@app.route('/')
def index():
    return send_from_directory(FRONTEND_PATH, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(FRONTEND_PATH, path)):
        return send_from_directory(FRONTEND_PATH, path)
    return 'Not Found', 404

if __name__ == '__main__':
    # This is for local testing; production uses run.py
    app.run(debug=app.config['DEBUG'])