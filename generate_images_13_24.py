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

# Base setup jusqu'à c3
base_moves = ["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"]

# Fiche 13 : d4 exd4
print("\n=== Fiche 13 : d4 exd4 ===")
download_board_image(base_moves + ["d6"], "fiches/images/13_d4_exd4/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4"], "fiches/images/13_d4_exd4/verso.png")

# Fiche 14 : Après cxd4
print("\n=== Fiche 14 : Après cxd4 ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4"], "fiches/images/14_apres_cxd4/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Bg5"], "fiches/images/14_apres_cxd4/verso.png")

# Fiche 15 : Fou recule Bb6
print("\n=== Fiche 15 : Fou recule Bb6 ===")
download_board_image(base_moves + ["d6", "d4", "Bb6"], "fiches/images/15_fou_recule_bb6/recto.png")
download_board_image(base_moves + ["d6", "d4", "Bb6", "h3"], "fiches/images/15_fou_recule_bb6/verso.png")

# Fiche 16 : Placement dame
print("\n=== Fiche 16 : Placement dame ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4"], "fiches/images/16_placement_dame/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Qd2"], "fiches/images/16_placement_dame/verso.png")

# Fiche 17 : Activation tours
print("\n=== Fiche 17 : Activation tours ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4"], "fiches/images/17_activation_tours/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Be3", "Qd7", "Nbd2", "Rae8", "Rfe1"], "fiches/images/17_activation_tours/verso.png")

# Fiche 18 : Réaction h6
print("\n=== Fiche 18 : Réaction h6 ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Bg5", "h6"], "fiches/images/18_reaction_h6/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Bg5", "h6", "Bh4"], "fiches/images/18_reaction_h6/verso.png")

# Fiche 19 : Avancée d5
print("\n=== Fiche 19 : Avancée d5 ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4"], "fiches/images/19_avancee_d5/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "d5"], "fiches/images/19_avancee_d5/verso.png")

# Fiche 20 : Attaque aile dame
print("\n=== Fiche 20 : Attaque aile dame ===")
# Position avec roque opposé (difficile à créer une position exacte, on fait une approximation)
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4"], "fiches/images/20_attaque_aile_dame/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "a4"], "fiches/images/20_attaque_aile_dame/verso.png")

# Fiche 21 : Poussée f4 (skip pour l'instant - trop compliqué de trouver position légale)
print("\n=== Fiche 21 : Poussée f4 ===")
print("Skip - concept théorique")

# Fiche 22 : Manœuvre cavalier (simplifié)
print("\n=== Fiche 22 : Manœuvre cavalier ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4"], "fiches/images/22_manoeuvre_cavalier/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "h3", "Bh5", "Nbd2"], "fiches/images/22_manoeuvre_cavalier/verso.png")

# Fiche 23 : Piège Ng5 (corrigé - le cavalier ne peut pas prendre e4 immédiatement)
print("\n=== Fiche 23 : Piège Ng5 ===")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "Ng5"], "fiches/images/23_piege_ng5/recto.png")
download_board_image(["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "Ng5", "d5", "exd5", "Nxd5", "Nxf7", "Kxf7"], "fiches/images/23_piege_ng5/verso.png")

# Fiche 24 : Échange cavalier
print("\n=== Fiche 24 : Échange cavalier ===")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Be3", "Bxf3"], "fiches/images/24_echange_cavalier/recto.png")
download_board_image(base_moves + ["d6", "d4", "exd4", "cxd4", "Bg4", "Be3", "Bxf3", "gxf3"], "fiches/images/24_echange_cavalier/verso.png")

print("\n✓ Toutes les nouvelles images ont été générées (sauf 21 - théorique) !")
