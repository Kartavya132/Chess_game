import pandas
import numpy
import boards as bd
import piece as pc
import move as mv

turn = 0
board = pandas.DataFrame()


def refresh():
    global boards, turn
    turn += 1
    board = boards.board_df
    return board


def flow():
    turn, board = bd.new_game_board()
    while True:
        ch_b = board.to_numpy()
        if turn % 2 == 0:
            touch = [7, 8, 9, 10, 11, 12]
            opp = [1, 2, 3, 4, 5, 6]
        else:
            touch = [1, 2, 3, 4, 5, 6]
            opp = [7, 8, 9, 10, 11, 12]
        for i in range(0, 8):
            for j in range(0, 8):
                print(f" {ch_b[i][j]} ", end="")
            print()
        select = [None, None]
        while True:
            try:
                row, col = map(int, input("Enter location as: row col: ").split())
            except ValueError:
                print("Enter two numbers, for example: 6 0")
                continue

            if not (0 <= row < 8 and 0 <= col < 8):
                print("Coordinates must be between 0 and 7.")
                continue

            if ch_b[row, col] not in touch:
                print("Choose one of your pieces.")
                continue

            select = [row, col]
            break
        colour, name = (pc.piece_name(ch_b[select[0], select[1]])).split(" ")
        if name == "pawn":
            move_set = mv.pawn_rule(ch_b, select, opp)
        elif name == "knight":
            move_set = mv.knight_rules(ch_b, select, opp)
        elif name == "rook":
            move_set = mv.rook_rules(ch_b, select, opp)
        elif name == "bishop":
            move_set = mv.bishop_rule(ch_b, select, opp)
        elif name == "queen":
            move_set = mv.queen_rules(ch_b, select, opp)
        elif name == "king":
            move_set = mv.king_rules(ch_b, select, opp)
        else:
            print("There in the error")
        for i in range(0, 8):
            for j in range(0, 8):
                if [i, j] in move_set:
                    print(f"[{ch_b[i][j]}]", end="")
                else:
                    print(f" {ch_b[i][j]} ", end="")
            print()
        new_select = [None, None]
        while True:
            try:
                row, col = map(int, input("Enter location for move: row col: ").split())
            except ValueError:
                print("Enter two numbers, for example: 6 0")
                continue
            if not (0 <= row < 8 and 0 <= col < 8):
                print("Coordinates must be between 0 and 7.")
                continue

            if [row, col] not in move_set:
                print("Choose one of your pieces.")
                continue

            new_select = [row, col]
            break
        board = bd.update_board(ch_b, select, new_select, turn)
        turn += 1


def main():
    flow()


if __name__ == "__main__":
    main()
