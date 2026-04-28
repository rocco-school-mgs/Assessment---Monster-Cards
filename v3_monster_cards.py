"""Monster Card Catalogue - v3
Adds validation functions and add_card() so the user can add new cards.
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

# VALIDATION FUNCTIONS

def is_valid_stat(value):
    #Check that a stat value is an integer between STAT_MIN and STAT_MAX.
    try:
        num = int(value)
        return STAT_MIN <= num <= STAT_MAX
    except (ValueError, TypeError):
        return False

def is_valid_name(name):
    #Check that a card name is not blank and not already in the catalogue.
    if name is None or name.strip() == "":
        return False, "Name cannot be blank."
    if name.strip() in catalogue:
        return False, f"'{name.strip()}' already exists in the catalogue."
    return True, ""

def validate_stats(values):
    #Check a list of stat values (Strength, Speed, Stealth, Cunning).
    #Returns (True, [ints]) if all valid, or (False, error_message) if not.
    validated = []
    for i, field in enumerate(STAT_FIELDS):
        if not is_valid_stat(values[i]):
            return False, f"{field} must be a whole number between {STAT_MIN} and {STAT_MAX}."
        validated.append(int(values[i]))
    return True, validated

# ADD CARD

def add_card():
    #Allow the user to add a new monster card to the catalogue.
    while True:
        # Get the card name
        name = easygui.enterbox(
            msg="Enter the name for the new monster card:",
            title="Add Card - Name"
        )

        # User cancelled
        if name is None:
            return
        valid, error_msg = is_valid_name(name)
        if not valid:
            easygui.msgbox(f"Invalid name: {error_msg}\nPlease try again.", title="Error")
            continue
        name = name.strip()
        # Get the stat values
        stat_values = easygui.multenterbox(
            msg=f"Enter stats for '{name}'\n(Each value must be a whole number from {STAT_MIN} to {STAT_MAX})",
            title="Add Card - Stats",
            fields=STAT_FIELDS
        )

        # User cancelled
        if stat_values is None:
            return
        # Validate stats, loop until valid
        valid_stats, result = validate_stats(stat_values)
        if not valid_stats:
            easygui.msgbox(f"Invalid input: {result}\nPlease try again.", title="Error")
            continue
        # Build the new card
        new_card = {STAT_FIELDS[i]: result[i] for i in range(len(STAT_FIELDS))}
        # Show the card and ask for confirmation
        card_summary = format_card(name, new_card)
        choice = easygui.buttonbox(
            msg=f"Please confirm the new card details:\n\n{card_summary}",
            title="Confirm New Card",
            choices=["Add Card", "Make a Change", "Cancel"]
        )

        if choice == "Add Card":
            catalogue[name] = new_card
            easygui.msgbox(f"'{name}' has been added to the catalogue!", title="Success")
            return
        elif choice == "Make a Change":
            # Loop back to start so user can re-enter everything
            continue
        else:
            # Cancel
            return

# Temporary test - run add_card then display to confirm it was added
add_card()
display_catalogue()