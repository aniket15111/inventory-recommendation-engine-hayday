import pandas as pd
import math
from data import levels_unlocks_df, category_config_df

def round_to_25(number):
    """Rounds any number to the nearest multiple of 25."""
    return int(round(number / 25.0) * 25)

def calculate_storage_limits(level, barn_size):
    # 1. Cap level at 126 for item lookups
    lookup_level = min(level, 126)
    
    # 2. Get the specific row from your CSV
    level_match = levels_unlocks_df[levels_unlocks_df["Level"] == lookup_level]
    if level_match.empty:
        return {"error": "Level data not found"}
    
    level_row = level_match.iloc[0]
    results = {}
    total_allocated = 0
    
    # Mapping for your CSV columns
    col_map = {
        "Dairy": "DairyCount",
        "Sugars": "SugarCount",
        "AnimalProducts": "AnimalCount",
        "AllFoods": "FoodCount"
    }

    for _, cfg in category_config_df.iterrows():
        cat = cfg["Category"]
        
        # Calculate share based on the barn size and config percentage (sums to 0.95)
        raw_share = barn_size * cfg["Percent"]
        share = round_to_25(raw_share)
        
        # Logic for Land Clearing unlock
        if cat == "LandClearing" and level < 5:
            results[cat] = {"recommendation": "Locked", "total_space": 0}
            continue

        if cat in col_map:
            unlocked = int(level_row[col_map[cat]])
            if unlocked > 0:
                # Calculate items; SafetyFactor < 1.0 increases the recommendation count
                suggested = int(share / (unlocked * cfg["SafetyFactor"]))
                
                # UPDATED DYNAMIC CAP: 
                # Prevents 30-item bottleneck for Dairy/Sugars in large barns
                if barn_size > 15000:
                    max_val = 200
                elif barn_size > 3000:
                    max_val = 120 
                else:
                    max_val = 30
                
                suggested = max(2, min(max_val, suggested))
                
                cat_total = suggested * unlocked
                results[cat] = {
                    "recommendation": f"Keep {suggested} each",
                    "count": unlocked,
                    "total_space": cat_total
                }
                total_allocated += cat_total
            else:
                results[cat] = {"recommendation": "None", "total_space": 0}
        else:
            # For Expansion/Land Clearing pools
            results[cat] = {
                "recommendation": f"Total limit: {share} items",
                "total_space": share
            }
            total_allocated += share

    # Summary showing actual free space remaining after rounding
    results["summary"] = {
        "actual_barn_capacity": barn_size,
        "used_by_app": total_allocated,
        "free_space_remaining": barn_size - total_allocated,
        "percent_free": round(((barn_size - total_allocated) / barn_size) * 100, 1)
    }

    return results