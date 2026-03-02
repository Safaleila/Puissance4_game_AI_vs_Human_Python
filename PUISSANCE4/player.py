from minmax import minimax  # Importe la fonction minimax (algorithme d'IA) depuis le fichier minmax.py

# Classe représentant un joueur humain
class HumanPlayer:
    def __init__(self, player_number):
        self.player_number = player_number  # 1 ou 2 selon le joueur

    def get_move(self, board):
        # Demande à l'utilisateur de saisir un coup valide (colonne entre 0 et 6)
        valid_moves = board.get_valid_moves()
        move = -1
        while move not in valid_moves:
            try:
                move = int(input(f"Joueur {self.player_number}, saisissez votre coup (0-6): "))
            except ValueError:
                continue  # Ignore l'erreur et redemande une entrée valide
        return move  # Retourne le coup choisi par l'utilisateur

# Classe représentant un joueur IA
class AIPlayer:
    def __init__(self, player_number, difficulty='medium'):
        self.player_number = player_number  # 1 ou 2 selon le joueur IA
        self.difficulty = difficulty  # Niveau de difficulté choisi : easy, medium, ou hard
        self.depth = self.set_depth(difficulty)  # Définit la profondeur de recherche selon la difficulté

    def set_depth(self, difficulty):
        # Définit la profondeur de recherche pour l'algorithme Minimax en fonction de la difficulté
        if difficulty == 'facile':
            return 2  # L'IA réfléchit à 2 coups d'avance
        elif difficulty == 'moyen':
            return 4  # 4 coups d'avance
        elif difficulty == 'difficile':
            return 6  # 6 coups d'avance
        else:
            return 4  # Valeur par défaut : difficulté moyenne

    def get_move(self, board):
        # Utilise l'algorithme Minimax avec élagage alpha-bêta pour choisir le meilleur coup
        move, _ = minimax(board, self.depth, -float('inf'), float('inf'), True, self.player_number)
        return move  # Retourne le coup choisi par l'IA
