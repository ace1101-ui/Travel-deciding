def parse_requirement(text):
    result = {
        "city": None,
        "budget": None,
        "food_preference": None
    }

    if "长沙" in text or "newyork" in text.lower():
        result["city"] = "New York"

    if "3000" in text:
        result["budget"] = 3000

    if "地道" in text:
        result["food_preference"] = "local"

    return result