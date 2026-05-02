def plan_trip(spots, restaurants):
    plan = []

    time = 9

    for spot in spots:
        if time >= spot["open"] and time + 2 <= spot["close"]:
            plan.append({
                "time": f"{time}:00",
                "event": f"Visit {spot['name']}"
            })
            time += 2

            # 插入吃饭
            if restaurants:
                r = restaurants.pop(0)
                plan.append({
                    "time": f"{time}:00",
                    "event": f"Eat at {r['name']}"
                })
                time += 1

    return plan