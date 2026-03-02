# Importation des classes nécessaires depuis les fichiers game.py et player.py
from game import Board  # Gère la grille, les coups joués et la logique du jeu
from player import HumanPlayer, AIPlayer  # Définit le joueur humain et l'IA

# Fonction principale qui contient la boucle de jeu
def main():
    board = Board()  # Crée un plateau vide (objet Board)
    human = HumanPlayer(1)  # Initialise le joueur humain avec le numéro 1 (pions rouges )
    ai = AIPlayer(2)  # Initialise le joueur IA avec le numéro 2 (pions jaunes)

    current_player = human  # Le joueur humain commence la partie

    # Boucle principale du jeu
    while True:
        board.print_board()  # Affiche la grille actuelle dans la console
        valid_moves = board.get_valid_moves()  # Récupère les colonnes encore jouables

        move = current_player.get_move(board)  # Demande au joueur actuel de choisir une colonne

        if move in valid_moves:  # Si le coup est valide (colonne non pleine)
            board.make_move(move, current_player.player_number)  # Joue le coup dans la grille

            # Vérifie si le joueur actuel a gagné après ce coup
            if board.check_winner(current_player.player_number):
                board.print_board()  # Affiche le plateau final
                print(f"Joueur {current_player.player_number} a gagné!")  # Affiche le vainqueur
                break  # Fin du jeu

            # Vérifie si la grille est pleine (match nul)
            if board.is_full():
                board.print_board()
                print("Match nul !")  # Affiche le match nul
                break  # Fin du jeu

            # Change de joueur (passe à l'autre)
            current_player = ai if current_player == human else human
        else:
            print("Action invalide. Réessayez encore.")  # Si le joueur entre un mauvais coup

# Lancement du programme si ce fichier est exécuté directement
if __name__ == "__main__":
    main()
