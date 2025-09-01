# DNS Cache Monitor

This project is a simple DNS cache monitoring tool with a Flask backend and a basic frontend. It monitors DNS queries, analyzes them for threats, and provides API endpoints for querying data.

## Structure
- **backend/**: Flask application, models, services, routes, and config.
- **frontend/**: HTML, CSS, JS for the user interface.
- **data/logs/**: Directory for log files.
- **run.py**: Entry point to run the application.

## Setup
1. Install dependencies: `pip install -r backend/requirements.txt`
2. Run the app: `python run.py`

## Usage
- Access the frontend at `http://localhost:5000/`
- API endpoints: `/api/queries`, `/monitoring/threats`