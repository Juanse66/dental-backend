# cavity_scanner.py
# Endpoint: POST /api/scan
# Input:  multipart image file
# Output: findings, overall risk, confidence

from flask import Blueprint, request, jsonify
from PIL import Image
import io

cavity_scanner_bp = Blueprint("cavity_scanner", __name__)

SEVERITY_THRESHOLDS = {
    "severe":   (0,   80),
    "moderate": (80,  140),
    "early":    (140, 190),
    "none":     (190, 256),
}

def brightness_to_severity(brightness):
    for severity, (low, high) in SEVERITY_THRESHOLDS.items():
        if low <= brightness < high:
            return severity
    return "none"

def analyze_image(img: Image.Image):
    """
    Splits the image into 4 quadrants and samples brightness in each.
    In production: replace this function with your ML model inference.
    Returns a list of findings.
    """
    img_gray = img.convert("L").resize((224, 224))
    w, h = img_gray.size
    quadrants = [
        ("Upper Left",  (0,     0,     w//2, h//2), "16"),
        ("Upper Right", (w//2,  0,     w,    h//2), "26"),
        ("Lower Left",  (0,     h//2,  w//2, h   ), "36"),
        ("Lower Right", (w//2,  h//2,  w,    h   ), "46"),
    ]
    findings = []
    for name, box, tooth_id in quadrants:
        region = img_gray.crop(box)
        pixels = list(region.getdata())
        avg_brightness = sum(pixels) / len(pixels)
        severity = brightness_to_severity(avg_brightness)

        status = "none"
        if severity != "none":
            # Simulate resin progression detection
            status = "progressing" if avg_brightness < 110 else "new"

        findings.append({
            "toothId":    tooth_id,
            "location":   name,
            "severity":   severity,
            "status":     status,
            "brightness": round(avg_brightness, 1),
            "confidence": round(min(0.70 + (255 - avg_brightness) / 1000, 0.95), 2),
        })
    return findings

@cavity_scanner_bp.route("/api/scan", methods=["POST"])
def scan():
    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        img = Image.open(io.BytesIO(file.read()))
    except Exception:
        return jsonify({"error": "Could not read image file"}), 400

    findings = analyze_image(img)

    severity_rank = {"severe": 3, "moderate": 2, "early": 1, "none": 0}
    max_severity = max(findings, key=lambda f: severity_rank[f["severity"]])

    overall_risk = (
        "high"   if max_severity["severity"] == "severe"   else
        "medium" if max_severity["severity"] in ("moderate", "early") else
        "low"
    )

    return jsonify({
        "findings":      findings,
        "overallRisk":   overall_risk,
        "recommendsVisit": overall_risk != "low",
        "analyzedAt":    "2026-05-25T00:00:00Z",  # replace with datetime.utcnow().isoformat()
    })