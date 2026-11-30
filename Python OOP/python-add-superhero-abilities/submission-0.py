class SuperHero:
    """
    A class to represent a superhero.
    
    Attributes:
        name (str): The superhero's name
        power (str): The superhero's main superpower
        health (int): The superhero's health points
    """
    
    def __init__(self, name: str, power: str, health: int):
        self.name = name
        self.power = power
        self.health = health
    
    def attack(self):
        return(f"{self.name} attacks with {self.power}!")

    # TODO: Define attack method and implement it
    def heal(self, increase_health: int):
        self.health += increase_health
        return(f"{self.name} heals {increase_health} points. New health: {self.health}.")
    # TODO: Define heal method and implment it
     

# TODO: Create superhero instance
catwoman = SuperHero("Catwoman", "Agility", 120)

# TODO: Use the attack() and heal() method
print(catwoman.attack())
print(catwoman.heal(10))