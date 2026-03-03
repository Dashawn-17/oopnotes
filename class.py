class Hero:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.is_alive = True

    def __str__(self):
        return (f"Name: (self.name),"
                f"Health: (self.health),"
                f"Attack: (self.attack),"
                f"Alive: (self.is_alive)")



hero_leia = Hero("Leia",100,  150)
hero_lando = Hero("Lando", 95, 175)
hero_aria = Hero("Aria", 200,  200)

print("hero name_leia.name")
print("hero name_lando.name")
print("hero name_aria.name")

print(hero_leia.health)
print(hero_leia.attack)
print(hero_leia.is_alive)

print(hero_leia)
print(hero_lando)
print(hero_aria)