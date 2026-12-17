# XO Game

Tic-tac-toe in Pygame against a computer player that never loses. The computer uses minimax with alpha-beta pruning.

![The game after a loss](screenshots/game.png)

## Run it

```
pip install -r requirements.txt
python game.py
```

You play X and move first. The score stays on screen until you close the window.

## Check it

```
python test_game.py
```

This plays all 681 possible games against the computer. The computer wins 498 and draws 183.

## Files

- `game.py`: the game, the drawing and the minimax player
- `test_game.py`: the check above

Made by Hanan Dahi, AI student at Delta University.
