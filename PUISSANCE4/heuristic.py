def evaluate_board(board, player):
    opponent = 1 if player == 2 else 2
    score = 0

    # Bonus for center column control
    center_array = [board.board[r][board.columns // 2] for r in range(board.rows)]
    center_count = center_array.count(player)
    score += center_count * 3

    # Score based on groups of 4
    score += score_position(board, player)
    score -= score_position(board, opponent) * 1.2  # Penalize opponent opportunities a bit more

    return score

def score_position(board, player):
    score = 0

    def count_window(window):
        return window.count(player)

    # Horizontal
    for r in range(board.rows):
        for c in range(board.columns - 3):
            window = [board.board[r][c+i] for i in range(4)]
            score += evaluate_window(window, player)

    # Vertical
    for r in range(board.rows - 3):
        for c in range(board.columns):
            window = [board.board[r+i][c] for i in range(4)]
            score += evaluate_window(window, player)

    # Positive Diagonal
    for r in range(board.rows - 3):
        for c in range(board.columns - 3):
            window = [board.board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window, player)

    # Negative Diagonal
    for r in range(3, board.rows):
        for c in range(board.columns - 3):
            window = [board.board[r-i][c+i] for i in range(4)]
            score += evaluate_window(window, player)

    return score

def evaluate_window(window, player):
    score = 0
    opponent = 1 if player == 2 else 2

    if window.count(player) == 4:
        score += 100
    elif window.count(player) == 3 and window.count(0) == 1:
        score += 5
    elif window.count(player) == 2 and window.count(0) == 2:
        score += 2

    if window.count(opponent) == 3 and window.count(0) == 1:
        score -= 4

    return score
