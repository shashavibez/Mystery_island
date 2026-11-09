# Mystery_island

# The Lost Lighthouse

## About the Project

The Lost Lighthouse is a Python text-based adventure game.

The player wakes up on a mysterious island and must explore
different locations, collect useful objects, solve puzzles
and restore the lighthouse beacon to escape.

## Technologies Used

- Python 3
- Python unittest
- Git
- GitHub

## Project Structure

lost-lighthouse/
- main.py
- game.py
- tests/
    - __init__.py
    - test_game.py
- README.md
- .gitignore

## How to Run the Game

1. Install Python 3.
2. Open the project folder in your terminal.
3. Run:

   python main.py

## Game Rules

- The player starts at the Beach.
- The player starts with 5 energy points.
- The player must explore five locations.
- The player must collect a rope and lantern.
- The rope is required to cross the bridge.
- The lantern is required to light the lighthouse.
- The player loses if energy runs out before winning.

## How to Run Tests

Run:

python -m unittest discover -s tests -v

## Current Features

- Welcome screen
- Player name
- Player information
- Interactive menu
- Initial energy system
- Initial inventory system

## Future Features

- Movement between locations
- Item collection
- Puzzles
- Energy management
- Winning and losing conditions
- Replay functionality