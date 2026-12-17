# XO Game

**Play it online:** https://hananggg3332-boop.github.io/XO-Game/ ([العربية](https://hananggg3332-boop.github.io/XO-Game/?lang=ar))

Tic-tac-toe in Pygame against a computer player that never loses. The computer uses minimax with alpha-beta pruning.

![The game after a loss](screenshots/game.png)

## Web version

`index.html` is the same game for the browser, with three levels and a switch that shows how each move ends if both sides play perfectly. It needs no installation.

![Web version](screenshots/web.png)

## Run the desktop version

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

- `index.html`: the web version
- `game.py`: the desktop game, the drawing and the minimax player
- `test_game.py`: the check above

Made by Hanan Dahi, AI student at Delta University.
