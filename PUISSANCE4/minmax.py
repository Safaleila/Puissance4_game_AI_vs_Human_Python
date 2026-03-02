from heuristic import evaluate_board

def minimax(board, depth, alpha, beta, maximizing_player, player_number):
    valid_moves = board.get_valid_moves()
    is_terminal = board.is_full() or any(board.check_winner(p) for p in [1, 2])

    if depth == 0 or is_terminal:
        if is_terminal:
            if board.check_winner(player_number):
                return (None, float('inf'))
            elif board.check_winner(3 - player_number):
                return (None, -float('inf'))
            else:
                return (None, 0)
        else:
            return (None, evaluate_board(board, player_number))

    if maximizing_player:
        value = -float('inf')
        best_move = None
        for move in valid_moves:
            new_board = board.copy()
            new_board.make_move(move, player_number)
            _, new_score = minimax(new_board, depth-1, alpha, beta, False, player_number)
            if new_score > value:
                value = new_score
                best_move = move
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_move, value
    else:
        value = float('inf')
        best_move = None
        for move in valid_moves:
            new_board = board.copy()
            new_board.make_move(move, 3 - player_number)
            _, new_score = minimax(new_board, depth-1, alpha, beta, True, player_number)
            if new_score < value:
                value = new_score
                best_move = move
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_move, value
