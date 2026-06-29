# cdcp_calculator.py
# Endpoint: POST /api/cdcp
# Input:  JSON { totalCAD: number, adjustedFamilyIncome: number, patientAge: number }
# Output: coverage breakdown and final out-of-pocket cost
#
# Source: canada.ca/en/services/benefits/dental/dental-care-plan/coverage.html

from flask import Blueprint, request, jsonify

cdcp_calculator_bp = Blueprint("cdcp_calculator", __name__)

# Official CDCP income brackets (2025-2026 benefit year)
INCOME_BRACKETS = [
    {"maxIncome": 69999,  "coveragePct": 100, "label": "Under $70,000"},
    {"maxIncome": 79999,  "coveragePct": 60,  "label": "$70,000 – $79,999"},
    {"maxIncome": 89999,  "coveragePct": 40,  "label": "$80,000 – $89,999"},
    {"maxIncome": float("inf"), "coveragePct": 0, "label": "$90,000 and above"},
]

# Covered procedure categories (Schedule A — no preauthorization needed)
COVERED_CATEGORIES = [
    "Diagnostic and preventive services (exams, x-rays, fluoride, cleanings)",
    "Permanent and temporary fillings (restorations)",
    "Root canal treatments",
    "Periodontal (gum) treatments",
    "Dentures and related services",
]

NOT_COVERED = [
    "Cosmetic procedures",
    "Dental implants",
    "Orthodontics (braces)",
]

SCHEDULE_B = [
    "Crowns (require preauthorization)",
    "Bridges (require preauthorization)",
    "Prosthodontic services (require preauthorization)",
]

def get_bracket(income):
    for bracket in INCOME_BRACKETS:
        if income <= bracket["maxIncome"]:
            return bracket
    return INCOME_BRACKETS[-1]

@cdcp_calculator_bp.route("/api/cdcp", methods=["POST"])
def cdcp():
    body = request.get_json(silent=True)
    if not body:
        return jsonify({"error": "JSON body required"}), 400

    total_cad  = float(body.get("totalCAD", 0))
    income     = float(body.get("adjustedFamilyIncome", 0))
    age        = int(body.get("patientAge", 30))

    bracket    = get_bracket(income)
    eligible   = bracket["coveragePct"] > 0
    coverage   = bracket["coveragePct"]

    cdcp_pays  = round(total_cad * coverage / 100, 2) if eligible else 0.0
    patient_pays = round(total_cad - cdcp_pays, 2)

    notes = []
    if not eligible:
        notes.append("Income is above $90,000 — not eligible for CDCP coverage.")
        notes.append("Consider a private dental plan or Health Spending Account (HSA).")
    if age <= 17:
        notes.append("Sealants and preventive resin restorations are covered for patients 17 and under.")
    notes.append("Crowns, bridges, and prosthetics require CDCP preauthorization (Schedule B).")
    notes.append("CDCP pays at its own established fee schedule. "
                 "If your clinic charges more, you pay the difference.")

    return jsonify({
        "eligible":          eligible,
        "incomeRange":       bracket["label"],
        "coveragePercent":   coverage,
        "grossCostCAD":      total_cad,
        "cdcpPaysCAD":       cdcp_pays,
        "patientPaysCAD":    patient_pays,
        "coveredCategories": COVERED_CATEGORIES,
        "notCovered":        NOT_COVERED,
        "requiresPreauth":   SCHEDULE_B,
        "notes":             notes,
    })