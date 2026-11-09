def new_game(name):
    """
    Creates a new player and returns the player's information.
    """

    player = {
        "name": name,
        "location": "Beach",
        "energy": 5,
        "inventory": [],
        "game_over": False,
        "won": False
    }

    return player