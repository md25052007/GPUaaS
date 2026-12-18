from dataclasses import dataclass

@dataclass
class Player:
    name:str
    health:int
    level:int
    hunger:int
    armour:int
    weapon:str

    def is_hit(self,damage):
        self.health=self.health-damage


Steve=Player("Steve",100,1,10,10,"Sword")
Lapis=Player("Lapis",75,1,7,12,"Ki Blast")
Ippo=Player("Ippo",100,1,10,10,"Hands")
Lazuli=Player("Lazuli",100,1,10,10,"Axe")

players=[Steve,Lapis,Lazuli,Ippo]

Player.is_hit(Steve,15)


print(Steve.health)
