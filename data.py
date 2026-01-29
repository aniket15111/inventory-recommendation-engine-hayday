import pandas as pd

# Load your Excel data with the encoding fix for Excel-generated CSVs
try:
    levels_unlocks_df = pd.read_csv('hayday_data.csv', encoding='latin1')
except:
    levels_unlocks_df = pd.read_csv('hayday_data.csv', encoding='cp1252')

# Total Percent sums to 0.95, leaving 0.05 (5%) for free space
category_config_df = pd.DataFrame([
    {"Category": "Dairy", "Percent": 0.12, "SafetyFactor": 1.0},
    {"Category": "Sugars", "Percent": 0.12, "SafetyFactor": 1.0},
    {"Category": "AllFoods", "Percent": 0.58, "SafetyFactor": 0.85}, # Lowered to increase item counts
    {"Category": "Expansion", "Percent": 0.08, "SafetyFactor": 1.0},
    {"Category": "LandClearing", "Percent": 0.02, "SafetyFactor": 1.0}, # Minimal priority
    {"Category": "AnimalProducts", "Percent": 0.03, "SafetyFactor": 1.0}
])