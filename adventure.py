"""A small command-line choose-your-own-adventure game."""

START_SCENE = "crossroads"

# Story data is deliberately separate from the game-loop functions below.
SCENES = {
    "crossroads": {
        "text": (
            "You stand at a crossroads in a moonlit forest. "
            "A narrow trail leads east, while a muddy path heads south."
        ),
        "choices": {
            "1": ("Follow the narrow trail east.", "forest"),
            "2": ("Take the muddy path south.", "river"),
        },
    },
    "forest": {
        "text": (
            "The trail winds beneath ancient trees. "
            "You hear a rumble from a cave and smell smoke from a distant village."
        ),
        "choices": {
            "1": ("Explore the cave.", "cave"),
            "2": ("Walk toward the village.", "village"),
        },
    },
    "river": {
        "text": (
            "A cold river blocks your path. "
            "A crumbling bridge crosses it, and a village lies along the bank."
        ),
        "choices": {
            "1": ("Cross the crumbling bridge.", "bridge"),
            "2": ("Visit the village.", "village"),
        },
    },
    "cave": {
        "text": (
            "Inside the cave, a sleeping dragon guards a chest of gold. "
            "The dragon's tail blocks the exit."
        ),
        "choices": {
            "1": ("Sneak past the dragon to the chest.", "ending_treasure"),
            "2": ("Wake the dragon and challenge it.", "dragon"),
        },
    },
    "village": {
        "text": (
            "The village elder offers you a map. "
            "A tall tower stands beyond the houses, while the river bridge is nearby."
        ),
        "choices": {
            "1": ("Climb the tower.", "tower"),
            "2": ("Head to the river bridge.", "bridge"),
        },
    },
    "tower": {
        "text": (
            "At the top of the tower, a friendly spirit waits beside a glowing door. "
            "A dark staircase descends behind you."
        ),
        "choices": {
            "1": ("Open the glowing door.", "ending_friend"),
            "2": ("Descend the dark staircase.", "ending_lost"),
        },
    },
    "bridge": {
        "text": (
            "The bridge groans under your feet. "
            "On the other side, a dragon circles overhead, and fog hides a side path."
        ),
        "choices": {
            "1": ("Face the dragon.", "dragon"),
            "2": ("Take the hidden side path.", "ending_lost"),
        },
    },
    "dragon": {
        "text": (
            "The dragon lowers its head. It does not attack; "
            "it seems to be asking for help with a thorn in its claw."
        ),
        "choices": {
            "1": ("Remove the thorn.", "ending_friend"),
            "2": ("Grab its treasure and run.", "ending_treasure"),
        },
    },
    "ending_treasure": {
        "text": (
            "You escape with the treasure and become the richest adventurer "
            "in the kingdom. Ending: The Treasure Hunter."
        ),
        "choices": {},
    },
    "ending_friend": {
        "text": (
            "You make a loyal friend and leave the forest together. "
            "Ending: The Friend of the Forest."
        ),
        "choices": {},
    },
    "ending_lost": {
        "text": (
            "The fog closes around you, and you wander until dawn. "
            "Ending: Lost in the Mist."
        ),
        "choices": {},
    },
}

ENDINGS = {
    "ending_treasure",
    "ending_friend",
    "ending_lost",
}


def play_game(input_func=input, output_func=print):
    """Play one adventure and return when an ending is reached."""
    scene_id = START_SCENE

    while scene_id not in ENDINGS:
        scene = SCENES[scene_id]
        output_func("\n" + scene["text"])

        for choice, (description, _) in scene["choices"].items():
            output_func(f"{choice}. {description}")

        valid_choices = scene["choices"]
        while True:
            choice = input_func("Choose a number: ").strip()
            if choice in valid_choices:
                scene_id = valid_choices[choice][1]
                break
            output_func(
                "Invalid choice. Enter one of the numbers shown: "
                + ", ".join(valid_choices)
            )

    output_func("\n" + SCENES[scene_id]["text"])


def ask_to_play_again(input_func=input, output_func=print):
    """Ask whether to play again, validating the response."""
    while True:
        answer = input_func("Play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        output_func("Please enter y or n.")


def main():
    """Run the game until the player chooses to stop."""
    while True:
        play_game()
        if not ask_to_play_again():
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
