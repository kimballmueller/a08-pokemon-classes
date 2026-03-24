# a08_pokemon_and_move_classes.py
# Team Members: Kimball Mueller, Adriel, Jane

import random

# =============================================================================
# KIMBALL — Move Class
# =============================================================================

class Move:
    def __init__(self, move_name, elemental_type, low_attack_points, high_attack_points):
        self.move_name = move_name
        self.elemental_type = elemental_type
        self.low_attack_points = low_attack_points
        self.high_attack_points = high_attack_points

    def get_info(self):
        return f"{self.move_name} (Type: {self.elemental_type}): {self.low_attack_points} to {self.high_attack_points} Attack Points"

    def generate_attack_value(self):
        return random.randint(self.low_attack_points, self.high_attack_points)


# =============================================================================
# ADRIEL — Pokemon Class (stub — Adriel will implement on her branch)
# =============================================================================

# class Pokemon:
#     def __init__(self, name, elemental_type, hit_points):
#         pass
#
#     def get_info(self):
#         # Returns: "<name> - Type: <elemental_type> - Hit Points: <hit_points>"
#         pass
#
#     def heal(self):
#         # Adds 15 to hit_points, prints: "<name> has been healed to <hit_points> hit points."
#         pass


# =============================================================================
# JANE — Main Logic (stub — Jane will implement on her branch)
# =============================================================================

# --- Part 1: Create 9 Move objects ---
# tackle       = Move("Tackle",        "Normal", 5,  20)
# quick_attack = Move("Quick Attack",  "Normal", 6,  25)
# slash        = Move("Slash",         "Normal", 10, 30)
# flamethrower = Move("Flamethrower",  "Fire",   5,  30)
# ember        = Move("Ember",         "Fire",   10, 20)
# water_gun    = Move("Water Gun",     "Water",  5,  15)
# hydro_pump   = Move("Hydro Pump",    "Water",  20, 25)
# vine_whip    = Move("Vine Whip",     "Grass",  10, 25)
# solar_beam   = Move("Solar Beam",    "Grass",  18, 27)

# move_list = [tackle, quick_attack, slash, flamethrower, ember,
#              water_gun, hydro_pump, vine_whip, solar_beam]

# --- Loop: randomly select 3 moves, print info + attack value, delete from list ---
# for _ in range(3):
#     chosen = random.choice(move_list)
#     print(chosen.get_info())
#     print("Generated attack value:", chosen.generate_attack_value())
#     move_list.remove(chosen)

# input("Press enter to continue...")

# --- Part 2: Create 3 Pokemon objects ---
# bulbasaur  = Pokemon("Bulbasaur",  "Grass", 60)
# charmander = Pokemon("Charmander", "Fire",  55)
# squirtle   = Pokemon("Squirtle",   "Water", 65)

# print(charmander.get_info())
# charmander.heal()
# print(charmander.get_info())

# pokemon_list = [bulbasaur, charmander, squirtle]
# for pokemon in pokemon_list:
#     print(pokemon.get_info())
