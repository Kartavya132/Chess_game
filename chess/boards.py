import pandas as pd
import numpy as np

board = [
    [6, 5, 4, 3, 2, 4, 5, 6],
    [1, 1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [7, 7, 7, 7, 7, 7, 7, 7],
    [12, 11, 10, 9, 8, 10, 11, 12],
]
new_board = board
board_df = pd.DataFrame(board)
# print(board_df)


def turn_board(turn, board_d):
    if turn % 2 == 1:
        return board_d
    return board_d.iloc[::-1, ::-1]


def new_data(board):
    board_df = board
    return board_df


def new_game_board():
    turn = 0
    return turn, board_df


def update_board(ch_b, pre_location, new_location, turn):
    arr = ch_b.copy()

    piece = arr[pre_location[0], pre_location[1]]
    arr[new_location[0], new_location[1]] = piece
    arr[pre_location[0], pre_location[1]] = 0

    board_d = pd.DataFrame(arr)
    return turn_board(turn, board_d)
