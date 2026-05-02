def check_conflicts(plan):
    seen = set()
    for item in plan:
        if item["time"] in seen:
            return False
        seen.add(item["time"])
    return True