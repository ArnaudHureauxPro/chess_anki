import requests
import chess
import os

def get_fen_position(fen_complet):
    """Extrait seulement la partie position du FEN"""
    return fen_complet.split()[0]

def download_board_image(moves, output_path):
    """Génère et télécharge l'image d'une position"""
    board = chess.Board()
    for move in moves:
        board.push_san(move)
    
    fen_position = get_fen_position(board.fen())
    url = f"https://chessboardimage.com/{fen_position}.png"
    
    response = requests.get(url, verify=False)
    if response.status_code == 200:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(response.content)
        print(f"✓ {output_path}")
        return True
    else:
        print(f"✗ Erreur {response.status_code} pour {output_path}")
        return False

# Fiche 01 : Premier coup
print("\n=== Fiche 01 : Premier coup ===")
download_board_image([], "fiches/images/01_premier_coup/recto.png")
download_board_image(["e4"], "fiches/images/01_premier_coup/verso.png")

# Fiche 02 : Cavalier roi
print("\n=== Fiche 02 : Cavalier roi ===")
download_board_image(["e4", "e5"], "fiches/images/02_cavalier_roi/recto.png")
download_board_image(["e4", "e5", "Nf3"], "fiches/images/02_cavalier_roi/verso.png")

# Fiche 03 : Fou roi
print("\n=== Fiche 03 : Fou roi ===")
download_board_image(["e4", "e5", "Nf3", "Nc6"], "fiches/images/03_fou_roi/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4"], "fiches/images/03_fou_roi/verso.png")

# Fiche 04 : Pion d3
print("\n=== Fiche 04 : Pion d3 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5"], "fiches/images/04_pion_d3/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3"], "fiches/images/04_pion_d3/verso.png")

# Fiche 05 : Roque
print("\n=== Fiche 05 : Roque ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6"], "fiches/images/05_roque/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O"], "fiches/images/05_roque/verso.png")

# Fiche 06 : Préparation d4
print("\n=== Fiche 06 : Préparation d4 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O"], "fiches/images/06_preparation_d4/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"], "fiches/images/06_preparation_d4/verso.png")

# Fiche 07 : Séquence complète (pas d'image pour les fiches théoriques)
print("\n=== Fiche 07 : Séquence complète ===")
download_board_image([], "fiches/images/07_sequence_complete/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"], "fiches/images/07_sequence_complete/verso.png")

# Fiche 08 : Plan d4
print("\n=== Fiche 08 : Plan d4 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"], "fiches/images/08_plan_d4/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3", "d6", "d4"], "fiches/images/08_plan_d4/verso.png")

# Fiche 09 : Réaction Na5
print("\n=== Fiche 09 : Réaction Na5 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3", "Na5"], "fiches/images/09_reaction_na5/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3", "Na5", "Bb3"], "fiches/images/09_reaction_na5/verso.png")

# Fiche 10 : Fou cases blanches
print("\n=== Fiche 10 : Fou cases blanches ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"], "fiches/images/10_fou_cases_blanches/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3", "d6", "Bg5"], "fiches/images/10_fou_cases_blanches/verso.png")

# Fiche 11 : Pourquoi d3
print("\n=== Fiche 11 : Pourquoi d3 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5"], "fiches/images/11_pourquoi_d3/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3"], "fiches/images/11_pourquoi_d3/verso.png")

# Fiche 12 : Ordre roque
print("\n=== Fiche 12 : Ordre roque ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6"], "fiches/images/12_ordre_roque/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O"], "fiches/images/12_ordre_roque/verso.png")

print("\n✓ Toutes les images ont été générées !")
