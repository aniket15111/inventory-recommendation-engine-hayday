from data import levels_unlocks_df, category_config_df

def calculate_storage_limits(level, barn_size,
                             min_per_item=2,
                             max_per_item=20):

    level_row = levels_unlocks_df[
        levels_unlocks_df["Level"] == level
    ]

    if level_row.empty:
        raise ValueError("Level not found")

    level_row = level_row.iloc[0]
    results = {}

    for _, cfg in category_config_df.iterrows():
        category = cfg["Category"]
        percent = cfg["Percent"]
        safety = cfg["SafetyFactor"]

        category_space = barn_size * percent

        if category in ["Dairy", "Sugars", "AnimalProducts", "AllFoods"]:
            unlock_col = {
                "Dairy": "DairyCount",
                "Sugars": "SugarCount",
                "AnimalProducts": "AnimalCount",
                "AllFoods": "FoodCount"
            }[category]

            unlocked_items = int(level_row[unlock_col])

            per_item = category_space / (unlocked_items * safety)
            per_item = int(per_item)
            per_item = max(min_per_item, per_item)
            per_item = min(max_per_item, per_item)

            results[category] = {
                "type": "per_item",
                "unlocked_items": unlocked_items,
                "recommended_each": per_item,
                "total_used_space": per_item * unlocked_items
            }
        else:
            results[category] = {
                "type": "total",
                "recommended_total": int(category_space)
            }

    return results
