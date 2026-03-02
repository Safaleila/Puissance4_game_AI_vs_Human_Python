class Board:
    def __init__(self):
        # Dimensions du plateau (6 lignes x 7 colonnes comme dans le vrai Puissance 4)
        self.rows = 6
        self.columns = 7
        # Création d'une grille vide (0 = vide, 1 ou 2 = pions des joueurs)
        self.board = [[0 for _ in range(self.columns)] for _ in range(self.rows)]

    def print_board(self):
        # Affiche le plateau ligne par ligne
        for row in self.board:
            print(' '.join(str(cell) for cell in row))
        print()  # Ligne vide pour séparer les tours

    def is_valid_move(self, column):
        # Vérifie si on peut encore jouer dans cette colonne (si le haut de la colonne est vide)
        return self.board[0][column] == 0

    def get_valid_moves(self):
        # Renvoie la liste des colonnes dans lesquelles un pion peut être joué
        return [c for c in range(self.columns) if self.is_valid_move(c)]

    def make_move(self, column, player):
        # Dépose le pion du joueur dans la colonne choisie, à la première case vide en partant du bas
        for row in reversed(range(self.rows)):
            if self.board[row][column] == 0:
                self.board[row][column] = player
                return True  # Coup réussi
        return False  # Si la colonne est pleine

    def check_winner(self, player):
        # Vérifie toutes les possibilités de 4 pions alignés pour le joueur donné

        # Vérifie les lignes (horizontal)
        for r in range(self.rows):
            for c in range(self.columns - 3):  # -3 car on regarde 4 pions
                if all(self.board[r][c+i] == player for i in range(4)):
                    return True

        # Vérifie les colonnes (vertical)
        for r in range(self.rows - 3):
            for c in range(self.columns):
                if all(self.board[r+i][c] == player for i in range(4)):
                    return True

        # Vérifie les diagonales montantes (de bas-gauche à haut-droite)
        for r in range(self.rows - 3):
            for c in range(self.columns - 3):
                if all(self.board[r+i][c+i] == player for i in range(4)):
                    return True

        # Vérifie les diagonales descendantes (de haut-gauche à bas-droite)
        for r in range(3, self.rows):
            for c in range(self.columns - 3):
                if all(self.board[r-i][c+i] == player for i in range(4)):
                    return True

        return False  # Pas de gagnant trouvé

    def is_full(self):
        # Vérifie si le plateau est plein (aucune case vide dans la ligne du haut)
        return all(self.board[0][col] != 0 for col in range(self.columns))

    def copy(self):
        # Crée une copie du plateau (utile pour simuler des coups, par exemple pour l'IA)
        new_board = Board()
        new_board.board = [row[:] for row in self.board]  # Copie profonde des lignes
        return new_board
