import pandas
import numpy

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
board_df = pandas.DataFrame(board)
# print(board_df)


def turn_board(turn):
    if turn % 2 == 0:
        return board_df
    else:
        return board_df.iloc[::-1, ::-1]


def new_data(board):
    board_df = board
    return board_df


def new_game_board():
    turn = 0
    return turn, board_df
