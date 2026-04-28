"""Monster Card Catalogue - v1
Sets up the monster card dictionary and constants.
Made by Rocco Ellena"""

import easygui

catalogue = {
    "Stoneling":  {"Strength": 7,  "Speed": 1,  "Stealth": 25, "Cunning": 15},
    "Vexscream":  {"Strength": 1,  "Speed": 6,  "Stealth": 21, "Cunning": 19},
    "Dawnmirage": {"Strength": 5,  "Speed": 15, "Stealth": 18, "Cunning": 22},
    "Blazegolem": {"Strength": 15, "Speed": 20, "Stealth": 23, "Cunning": 6},
    "Websnake":   {"Strength": 7,  "Speed": 15, "Stealth": 10, "Cunning": 5},
    "Moldvine":   {"Strength": 21, "Speed": 18, "Stealth": 14, "Cunning": 5},
    "Vortexwing": {"Strength": 19, "Speed": 13, "Stealth": 19, "Cunning": 2},
    "Rotthing":   {"Strength": 16, "Speed": 7,  "Stealth": 4,  "Cunning": 12},
    "Froststep":  {"Strength": 14, "Speed": 14, "Stealth": 17, "Cunning": 4},
    "Wispghoul":  {"Strength": 17, "Speed": 19, "Stealth": 3,  "Cunning": 2},
}

STAT_FIELDS = ["Strength", "Speed", "Stealth", "Cunning"]
STAT_MIN = 1
STAT_MAX = 25

# Temporary test - print catalogue to console to confirm data is correct
for name, stats in catalogue.items():
    print(f"{name}: {stats}")