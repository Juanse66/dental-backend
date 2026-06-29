# clinic_pricing.py
# Endpoint: POST /api/pricing
# Input:  JSON { estimatedBaseCostCAD: number }
# Output: list of Vancouver clinic quotes sorted by price

from flask import Blueprint, request, jsonify

clinic_pricing_bp = Blueprint("clinic_pricing", __name__)

# Real Vancouver clinics — multipliers based on 2025 BCDA fee guide variance
CLINICS = [
    {
        "id":            "eastvan",
        "name":          "East Van Dental Care",
        "address":       "1882 Commercial Dr, Vancouver",
        "neighborhood":  "Commercial Drive",
        "multiplier":    0.88,
        "rating":        4.5,
        "acceptsCDCP":   True,
        "waitWeeks":     1,
        "languages":     ["English", "Spanish", "Tagalog"],
    },
    {
        "id":            "ubc",
        "name":          "UBC Dental Clinic",
        "address":       "2199 Wesbrook Mall, Vancouver",
        "neighborhood":  "UBC",
        "multiplier":    0.72,   # teaching clinic
        "rating":        4.2,
        "acceptsCDCP":   True,
        "waitWeeks":     5,
        "languages":     ["English"],
        "note":          "Teaching clinic — longer wait, significantly lower fees",
    },
    {
        "id":            "broadway",
        "name":          "Broadway Family Dental",
        "address":       "1520 W Broadway, Vancouver",
        "neighborhood":  "Mount Pleasant",
        "multiplier":    0.95,
        "rating":        4.6,
        "acceptsCDCP":   True,
        "waitWeeks":     2,
        "languages":     ["English", "Punjabi"],
    },
    {
        "id":            "pacific",
        "name":          "Pacific Dental Centre",
        "address":       "789 W Georgia St, Vancouver",
        "neighborhood":  "Downtown",
        "multiplier":    1.20,
        "rating":        4.8,
        "acceptsCDCP":   True,
        "waitWeeks":     1,
        "languages":     ["English", "Mandarin", "French"],
    },
    {
        "id":            "richmond",
        "name":          "Richmond Smile Centre",
        "address":       "6551 No. 3 Rd, Richmond",
        "neighborhood":  "Richmond",
        "multiplier":    0.97,
        "rating":        4.7,
        "acceptsCDCP":   True,
        "waitWeeks":     1,
        "languages":     ["English", "Cantonese", "Mandarin"],
    },
]

@clinic_pricing_bp.route("/api/pricing", methods=["POST"])
def pricing():
    body = request.get_json(silent=True)
    if not body or "estimatedBaseCostCAD" not in body:
        return jsonify({"error": "Body must include 'estimatedBaseCostCAD'"}), 400

    base = float(body["estimatedBaseCostCAD"])

    quotes = []
    for clinic in CLINICS:
        total = round(base * clinic["multiplier"])
        quotes.append({
            "clinicId":     clinic["id"],
            "clinicName":   clinic["name"],
            "address":      clinic["address"],
            "neighborhood": clinic["neighborhood"],
            "totalCAD":     total,
            "rating":       clinic["rating"],
            "acceptsCDCP":  clinic["acceptsCDCP"],
            "waitWeeks":    clinic["waitWeeks"],
            "languages":    clinic["languages"],
            "note":         clinic.get("note", ""),
        })

    quotes.sort(key=lambda q: q["totalCAD"])
    return jsonify({"quotes": quotes, "baseCostCAD": base})