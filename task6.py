def greedy_algorithm(items, budget):
    """Greedy algorithm for selecting dishes to maximize calories within a budget."""

    items_with_calories_ratio = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"] if data["cost"] > 0 else 0
        items_with_calories_ratio.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": ratio
        })

    items_with_calories_ratio.sort(key=lambda x: x["ratio"], reverse=True)

    selected_items = []
    current_cost = 0
    total_calories = 0

    for item in items_with_calories_ratio:
        if current_cost + item["cost"] <= budget:
            selected_items.append(item["name"])
            current_cost += item["cost"]
            total_calories += item["calories"]

    return selected_items, current_cost, total_calories


def dynamic_programming(items, budget):
    """Dynamic Programming algorithm for selecting dishes to maximize calories within a budget"""

    item_list = list(items.items())
    n = len(item_list)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, data = item_list[i-1]
        cost = data["cost"]
        calories = data["calories"]

        for w in range(1, budget + 1):
            if cost <= w:
                include_item = calories + dp[i-1][w - cost]
                exclude_item = dp[i-1][w]

                dp[i][w] = max(include_item, exclude_item)
            else:
                dp[i][w] = dp[i-1][w]

    max_calories = dp[n][budget]

    selected_items = []
    current_budget = budget
    current_calories = max_calories

    for i in range(n, 0, -1):
        if current_calories != dp[i-1][current_budget]:
            name, data = item_list[i-1]
            cost = data["cost"]
            calories = data["calories"]

            selected_items.append(name)
            current_budget -= cost
            current_calories -= calories

    total_cost = budget - current_budget

    return selected_items, total_cost, max_calories


if __name__ == "__main__":
    budget = 100
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    # 1. Greedy
    selected_greedy, cost_greedy, calories_greedy = greedy_algorithm(
        items, budget)

    print("Результати жадібного алгоритму:")
    print(f"\tОбрані страви: {selected_greedy}")
    print(f"\tЗагальна вартість: ${cost_greedy}")
    print(f"\tЗагальна калорійність: {calories_greedy} ккал")

    # 2. Dynamic Programming
    selected_dp, cost_dp, calories_dp = dynamic_programming(items, budget)

    print("Результати динамічного програмування (Оптимальне рішення):")
    print(f"\tОбрані страви: {selected_dp}")
    print(f"\tЗагальна вартість: ${cost_dp}")
    print(f"\tЗагальна калорійність: {calories_dp} ккал")
