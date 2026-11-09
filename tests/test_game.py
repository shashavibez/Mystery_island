import unittest

from game import new_game


class TestNewGame(unittest.TestCase):

    def test_player_name(self):
        player = new_game("Shalom")

        self.assertEqual(player["name"], "Shalom")

    def test_initial_location(self):
        player = new_game("Shalom")

        self.assertEqual(player["location"], "Beach")

    def test_initial_energy(self):
        player = new_game("Shalom")

        self.assertEqual(player["energy"], 5)

    def test_empty_inventory(self):
        player = new_game("Shalom")

        self.assertEqual(player["inventory"], [])

    def test_game_not_over(self):
        player = new_game("Shalom")

        self.assertFalse(player["game_over"])

    def test_player_has_not_won(self):
        player = new_game("Shalom")

        self.assertFalse(player["won"])


if __name__ == "__main__":
    unittest.main()