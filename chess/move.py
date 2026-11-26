import piece as pc
import numpy as np
import pandas as pd


def pawn_rule(ch_b, location, opp):
    moves = []

    if ch_b[location[0] - 1, location[1] - 1] in opp:
        moves.append([location[0] - 1, location[1] - 1])
    if ch_b[location[0] - 1, location[1] + 1] in opp:
        moves.append([location[0] - 1, location[1] + 1])
    if (ch_b[location[0] - 1, location]) == 0:
        moves.append([location[0] - 1, location])
    return moves


def bishop_rule(ch_b, location, opp):
    moves = []
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1] - i] == 0) or (
            ch_b[location[0] - i, location[1] - i] in opp
        ):
            moves.append([location[0] - i], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1] - i] == 0) or (
            ch_b[location[0] + i, location[1] - i] in opp
        ):
            moves.append([location[0] + i], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1] + i] == 0) or (
            ch_b[location[0] - i, location[1] + i] in opp
        ):
            moves.append([location[0] - i], location[1] + i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1] + i] == 0) or (
            ch_b[location[0] + i, location[1] + i] in opp
        ):
            moves.append([location[0] + i], location[1] + i)
            continue
        else:
            break
    return moves


def rook_rules(ch_b, location, opp):
    moves = []
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1]] == 0) or (
            ch_b[location[0] - i, location[1]] in opp
        ):
            moves.append([location[0] - i], location[1])
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1]] == 0) or (
            ch_b[location[0] + i, location[1]] in opp
        ):
            moves.append([location[0] + i], location[1])
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0], location[1] - i] == 0) or (
            ch_b[location[0], location[1] - i] in opp
        ):
            moves.append([location[0]], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0], location[1] + i] == 0) or (
            ch_b[location[0], location[1] + i] in opp
        ):
            moves.append([location[0]], location[1] + i)
            continue
        else:
            break
    return moves


def queen_rules(ch_b, location, opp):
    moves = []
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1]] == 0) or (
            ch_b[location[0] - i, location[1]] in opp
        ):
            moves.append([location[0] - i], location[1])
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1]] == 0) or (
            ch_b[location[0] + i, location[1]] in opp
        ):
            moves.append([location[0] + i], location[1])
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0], location[1] - i] == 0) or (
            ch_b[location[0], location[1] - i] in opp
        ):
            moves.append([location[0]], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0], location[1] + i] == 0) or (
            ch_b[location[0], location[1] + i] in opp
        ):
            moves.append([location[0]], location[1] + i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1] - i] == 0) or (
            ch_b[location[0] - i, location[1] - i] in opp
        ):
            moves.append([location[0] - i], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1] - i] == 0) or (
            ch_b[location[0] + i, location[1] - i] in opp
        ):
            moves.append([location[0] + i], location[1] - i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] - i, location[1] + i] == 0) or (
            ch_b[location[0] - i, location[1] + i] in opp
        ):
            moves.append([location[0] - i], location[1] + i)
            continue
        else:
            break
    for i in range(1, 9):
        if (ch_b[location[0] + i, location[1] + i] == 0) or (
            ch_b[location[0] + i, location[1] + i] in opp
        ):
            moves.append([location[0] + i], location[1] + i)
            continue
        else:
            break
    return moves


def knight_rules(ch_b, location, opp):
    moves = []
    if (ch_b[location[0] + 2, location[1] + 1] == 0) or (
        ch_b[location[0] + 2, location[1] + 1] in opp
    ):
        moves.append([location[0] + 2, location[1] + 1])
    if (ch_b[location[0] - 2, location[1] + 1] == 0) or (
        ch_b[location[0] - 2, location[1] + 1] in opp
    ):
        moves.append([location[0] - 2, location[1] + 1])
    if (ch_b[location[0] + 2, location[1] - 1] == 0) or (
        ch_b[location[0] + 2, location[1] - 1] in opp
    ):
        moves.append([location[0] + 2, location[1] - 1])
    if (ch_b[location[0] - 2, location[1] - 1] == 0) or (
        ch_b[location[0] - 2, location[1] - 1] in opp
    ):
        moves.append([location[0] - 2, location[1] - 1])
    if (ch_b[location[0] + 1, location[1] + 2] == 0) or (
        ch_b[location[0] + 1, location[1] + 2] in opp
    ):
        moves.append([location[0] + 1, location[1] + 2])
    if (ch_b[location[0] + 1, location[1] - 2] == 0) or (
        ch_b[location[0] + 1, location[1] - 2] in opp
    ):
        moves.append([location[0] + 1, location[1] - 2])
    if (ch_b[location[0] - 1, location[1] + 2] == 0) or (
        ch_b[location[0] - 1, location[1] + 2] in opp
    ):
        moves.append([location[0] - 1, location[1] + 2])
    if (ch_b[location[0] - 1, location[1] - 2] == 0) or (
        ch_b[location[0] - 1, location[1] - 2] in opp
    ):
        moves.append([location[0] - 1, location[1] - 2])
    return moves


def king_rules(ch_b, location, opp):
    moves = []
    if (ch_b[location[0] + 1, location[1] + 1] == 0) or (
        ch_b[location[0] + 1, location[1] + 1] in opp
    ):
        if pc.see_check([location[0] + 1, location[1] + 1]):
            moves.append([[location[0] + 1, location[1] + 1]])
    if (ch_b[location[0] - 1, location[1] - 1] == 0) or (
        ch_b[location[0] - 1, location[1] - 1] in opp
    ):
        if pc.see_check([location[0] - 1, location[1] - 1]):
            moves.append([[location[0] - 1, location[1] - 1]])
    if (ch_b[location[0] - 1, location[1] + 1] == 0) or (
        ch_b[location[0] - 1, location[1] + 1] in opp
    ):
        if pc.see_check([location[0] - 1, location[1] + 1]):
            moves.append([[location[0] - 1, location[1] + 1]])
    if (ch_b[location[0] + 1, location[1] - 1] == 0) or (
        ch_b[location[0] + 1, location[1] - 1] in opp
    ):
        if pc.see_check([location[0] + 1, location[1] - 1]):
            moves.append([[location[0] + 1, location[1] - 1]])
    if (ch_b[location[0], location[1] + 1] == 0) or (
        ch_b[location[0], location[1] + 1] in opp
    ):
        if pc.see_check([location[0], location[1] + 1]):
            moves.append([[location[0], location[1] + 1]])
    if (ch_b[location[0], location[1] - 1] == 0) or (
        ch_b[location[0], location[1] - 1] in opp
    ):
        if pc.see_check([location[0], location[1] - 1]):
            moves.append([[location[0], location[1] - 1]])
    if (ch_b[location[0] - 1, location[1]] == 0) or (
        ch_b[location[0] - 1, location[1]] in opp
    ):
        if pc.see_check([location[0] - 1, location[1]]):
            moves.append([[location[0] - 1, location[1]]])
    if (ch_b[location[0] + 1, location[1]] == 0) or (
        ch_b[location[0] + 1, location[1]] in opp
    ):
        if pc.see_check([location[0] + 1, location[1]]):
            moves.append([[location[0] + 1, location[1]]])
    return moves
