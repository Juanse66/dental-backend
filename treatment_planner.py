# treatment_planner.py
# Endpoint: POST /api/plan
# Input:  JSON { findings: [...], overallRisk: "..." }
# Output: treatment plan options + recommended

from flask import Blueprint, request, jsonify

treatment_planner_bp = Blueprint("treatment_planner", __name__)

def generate_plans(findings, overall_risk):
    severe   = [f for f in findings if f["severity"] == "severe"]
    moderate = [f for f in findings if f["severity"] == "moderate"]
    early    = [f for f in findings if f["severity"] == "early"]
    progress = [f for f in findings if f["status"] == "progressing"]

    options = []

    # Plan A — always offered
    options.append({
        "id":          "plan_preventive",
        "name":        "Preventive Monitoring",
        "category":    "preventive",
        "urgency":     "low",
        "description": "Professional cleaning, fluoride, and app-based 6-month photo follow-up. "
                       "Best for early-stage or fully stable findings.",
        "affectedTeeth":         [f["toothId"] for f in early],
        "estimatedBaseCostCAD":  180,
    })

    # Plan B — moderate/progressing resins
    if moderate or progress:
        affected = list({f["toothId"] for f in moderate + progress})
        cost = 220 * len(affected)
        options.append({
            "id":          "plan_restorative",
            "name":        "Composite Resin Restoration",
            "category":    "restorative",
            "urgency":     "medium",
            "description": f"Composite resin fillings for {len(affected)} tooth surface(s). "
                           "Tooth-coloured, typically completed in one appointment.",
            "affectedTeeth":         affected,
            "estimatedBaseCostCAD":  cost,
        })

    # Plan C — severe/deep decay
    if severe:
        cost = 950 * len(severe)
        options.append({
            "id":          "plan_endodontic",
            "name":        "Root Canal + Crown",
            "category":    "endodontic",
            "urgency":     "high",
            "description": f"{len(severe)} tooth/teeth show deep decay requiring root canal therapy "
                           "followed by a porcelain crown.",
            "affectedTeeth":         [f["toothId"] for f in severe],
            "estimatedBaseCostCAD":  cost,
        })

    # Pick recommended by highest urgency
    priority = {"high": 3, "medium": 2, "low": 1}
    recommended = max(options, key=lambda o: priority[o["urgency"]])

    return {"options": options, "recommendedId": recommended["id"]}

@treatment_planner_bp.route("/api/plan", methods=["POST"])
def plan():
    body = request.get_json(silent=True)
    if not body or "findings" not in body:
        return jsonify({"error": "Body must include 'findings' array"}), 400

    findings    = body["findings"]
    overall_risk = body.get("overallRisk", "low")

    result = generate_plans(findings, overall_risk)
    return jsonify(result)