from services.mock_data_service import get_spots, get_restaurants

def search_info(requirement):
    city = requirement.get("city")

    if not city:
        return {
            "spots": [],
            "restaurants": []
        }

    # 模拟“并发搜索”
    spots = get_spots(city)
    restaurants = get_restaurants(city)

    # 你可以在这里加过滤逻辑（更真实）
    if requirement.get("food_preference") == "local":
        restaurants = [r for r in restaurants if "Local" in r["name"] or "Pizza" in r["name"]]

    return {
        "spots": spots,
        "restaurants": restaurants
    }