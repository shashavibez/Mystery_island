def welcome_player():
    print("==============================")
    print("     THE LOST LIGHTHOUSE")
    print("==============================")

    print()
    print("You wake up on a mysterious island.")
    print("A storm has destroyed your escape route.")
    print("Your mission is to restore the lighthouse.")
    print("Find useful objects and escape the island!")
    print()


def start_game():
    welcome_player()

    player_name = input("Enter your name: ")

    print()
    print(f"Welcome, {player_name}!")
    print("Your adventure begins at the Beach.")
    print()


start_game()