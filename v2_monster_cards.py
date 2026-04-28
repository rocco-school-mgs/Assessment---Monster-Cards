"""Monster Card Catalogue - v2
Adds format_card() and display_catalogue() so the user can view all cards.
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

# DISPLAY FUNCTIONS

def format_card(name, stats):
    #Return a formatted string showing a single monster card's details.
    lines = [f"  Monster: {name}", "-" * 30]
    for field in STAT_FIELDS:
        lines.append(f"  {field:<12}: {stats[field]}")
    return "\n".join(lines)

def display_catalogue():
    #Output the full catalogue to the Python console and show it in a GUI textbox.
    if not catalogue:
        easygui.msgbox("The catalogue is empty.", title="Full Catalogue")
        return

    # Build the display text
    lines = ["=" * 40, "     MONSTER CARD CATALOGUE", "=" * 40, ""]
    for name, stats in catalogue.items():
        lines.append(format_card(name, stats))
        lines.append("")
    lines.append(f"Total cards: {len(catalogue)}")
    output = "\n".join(lines)
    # Print to console (as required by the specification)
    print(output)
    # Display in GUI
    easygui.textbox(msg="Full Monster Card Catalogue:", title="Catalogue", text=output)

# Temporary test - display the catalogue
display_catalogue()