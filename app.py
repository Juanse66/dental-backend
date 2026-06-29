# app.py  — main Flask server
# Imports all 4 components and exposes them as separate API endpoints

from flask import Flask
from flask_cors import CORS

from cavity_scanner import cavity_scanner_bp
from treatment_planner import treatment_planner_bp
from clinic_pricing import clinic_pricing_bp
from cdcp_calculator import cdcp_calculator_bp

app = Flask(__name__)
CORS(app)  # allows the React frontend to talk to this server

# Register each component as its own Blueprint (independent module)
app.register_blueprint(cavity_scanner_bp)
app.register_blueprint(treatment_planner_bp)
app.register_blueprint(clinic_pricing_bp)
app.register_blueprint(cdcp_calculator_bp)

@app.route("/health")
def health():
    return {"status": "ok", "message": "ResinTrack API is running"}

if __name__ == "__main__":
    app.run(debug=True, port=5000)