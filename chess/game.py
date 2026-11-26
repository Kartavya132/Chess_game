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
    