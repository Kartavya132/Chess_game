import piece as pc
import numpy as np
import pandas as pd


def pawn_rule(ch_b, location, opp):
    moves = []

    if ch_b[location[0] - 1, location[1] - 1] in opp:
        moves.append([location[0] - 1, location[1] - 1])
    if ch_b[location[0] - 1, location[1] + 1] in opp:
        moves.append([location[0] - 1, location[1] + 1])
    if (ch_b[location[0] - 1, location[1]]) == 0:
        moves.append([location[0] - 1, location[1]])
    return moves


def _sliding_moves(ch_b, location, opp, directions):
    moves = []
    rows, cols = ch_b.shape

    for row_step, col_step in directions:
        row, col = location
        while True:
            row += row_step
            col += col_step

            if not (0 <= row < rows and 0 <= col < cols):
                break

            target = ch_b[row, col]
            if target == 0:
                moves.append([row, col])
                continue
            if target in opp:
                moves.append([row, col])
            break

    return moves


def bishop_rule(ch_b, location, opp):
    return _sliding_moves(ch_b, location, opp, [(-1, -1), (1, -1), (-1, 1), (1, 1)])


def rook_rules(ch_b, location, opp):
    return _sliding_moves(ch_b, location, opp, [(-1, 0), (1, 0), (0, -1), (0, 1)])


def queen_rules(ch_b, location, opp):
    directions = [
        (-1, -1),
        (1, -1),
        (-1, 1),
        (1, 1),
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]
    return _sliding_moves(ch_b, location, opp, directions)


def knight_rules(ch_b, location, opp):
    moves = []
    rows, cols = ch_b.shape
    offsets = [(2, 1), (-2, 1), (2, -1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]

    for row_offset, col_offset in offsets:
        row = location[0] + row_offset
        col = location[1] + col_offset

        if 0 <= row < rows and 0 <= col < cols:
            if ch_b[row, col] == 0 or ch_b[row, col] in opp:
                moves.append([row, col])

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
