import json , loot_box
from datetime import datetime

try :
    with open ("savegame.json", "r") as f:
        save = json.load(f)
except FileNotFoundError :
    save = {"gold": 0, "bag": [], "last_opened": ""}

gold, item = loot_box.open_box()
save["gold"] += gold
save["bag"].append(item)
save["last_opened"] = datetime.now().strftime("%Y-%m-%d %H:%M")

with open ("savegame.json", "w") as f:
    json.dump(save, f, indent=4)

print(save["gold"])
print(save["bag"])
print(save["last_opened"])