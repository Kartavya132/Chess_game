def piece_name(piece_no):
    if piece_no == 0:
        return None

    pieces = {
        "pawn": [1, 7],
        "king": [2, 8],
        "queen": [3, 9],
        "bishop": [4, 10],
        "knight": [5, 11],
        "rook": [6, 12],
    }

    for name, numbers in pieces.items():
        if piece_no in numbers:
            color = "black" if piece_no >= 7 else "white"
            return f"{color} {name}"

    return "unknown piece"
