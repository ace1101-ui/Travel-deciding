from flask import Flask, request, jsonify
from agents.requirement_agent import parse_requirement
from agents.planner_agent import plan_trip
from agents.conflict_agent import check_conflicts
from agents.booking_agent import book
from services.mock_data_service import get_spots, get_restaurants

app = Flask(__name__)

@app.route("/plan")
def plan():
    q = request.args.get("q")

    req = parse_requirement(q)

    spots = get_spots(req["city"])
    restaurants = get_restaurants(req["city"])

    plan = plan_trip(spots, restaurants)

    if not check_conflicts(plan):
        return jsonify({"error": "时间冲突"})

    booking = book(plan)

    return jsonify({
        "requirement": req,
        "plan": plan,
        "booking": booking
    })

if __name__ == "__main__":
    app.run(debug=True)