import pandas
import numpy
import boards as boards

turn = 0
board = pandas.DataFrame()


def refresh():
    global boards, turn
    turn += 1
    board = boards.board_df
    return board


def flow():
    turn, board = boards.new_board()
    while True:
        if turn % 2 == 0:
            touch = [7, 8, 9, 10, 11, 12]
            opp = [1, 2, 3, 4, 5, 6]
        else:
            touch = [1, 2, 3, 4, 5, 6]
            opp = [7, 8, 9, 10, 11, 12]
