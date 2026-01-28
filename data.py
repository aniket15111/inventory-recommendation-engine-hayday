import pandas as pd

levels_unlocks_df = pd.DataFrame({
    "Level": list(range(1, 21)),
    "DairyCount": [1,1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3,3,3,3],
    "SugarCount": [1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2],
    "AnimalCount": [2,2,2,2,3,3,3,3,3,3,4,4,4,4,4,4,5,5,5,5],
    "FoodCount": [2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,12]
})

category_config_df = pd.DataFrame({
    "Category": [
        "Dairy","Sugars","AnimalProducts","AllFoods",
        "ExpansionItems","MineTools","AxesAndSaws","FreeBuffer"
    ],
    "Percent": [0.10,0.08,0.12,0.20,0.25,0.08,0.07,0.10],
    "SafetyFactor": [1.3,1.3,1.25,1.4,None,None,None,None]
})
