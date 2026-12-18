import pandas as pd
from player_dataclass import players

df=pd.DataFrame(
    [{
    "Name":p.name,
    "Health":p.health,
    "Level":p.level,
    "Hunger":p.hunger,
    "Armour":p.armour,
    "Weapon":p.weapon
    }
    for p in players]
)

print("Dataframe: ",df)

df=df.sort_values(by="Health")

filtered=df[df["Health"]<85]

filtered.to_csv("players.csv")
