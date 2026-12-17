"""Plays every possible game against the computer and checks that it never loses.

Run:  python test_game.py
"""
import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import game

results = {"computer wins": 0, "draw": 0}


def play():
    """Try every human move from the current board, with the computer answering each one."""
    for r in range(3):
        for c in range(3):
            if game.board[r, c] != 0:
                continue
            before = game.board.copy()
            game.board[r, c] = 1
            assert not game.check_win(game.board, 1), f"The human won:\n{game.board}"
            if 0 not in game.board:
                results["draw"] += 1
            else:
                game.ai_move()
                if game.check_win(game.board, 2):
                    results["computer wins"] += 1
                else:
                    play()
            game.board[:] = before


play()
print("Games played:", sum(results.values()), results)
