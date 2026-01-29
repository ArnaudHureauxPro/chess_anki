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

# Fiche 37 : d5
print("\n=== Fiche 37 : QGD d5 ===")
download_board_image(["d4"], "fiches/images/37_qgd_d5/recto.png")
download_board_image(["d4", "d5"], "fiches/images/37_qgd_d5/verso.png")

# Fiche 38 : e6
print("\n=== Fiche 38 : QGD e6 ===")
download_board_image(["d4", "d5", "c4"], "fiches/images/38_qgd_e6/recto.png")
download_board_image(["d4", "d5", "c4", "e6"], "fiches/images/38_qgd_e6/verso.png")

# Fiche 39 : Nf6
print("\n=== Fiche 39 : QGD Nf6 ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3"], "fiches/images/39_qgd_nf6/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6"], "fiches/images/39_qgd_nf6/verso.png")

# Fiche 40 : Be7
print("\n=== Fiche 40 : QGD Be7 ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5"], "fiches/images/40_qgd_be7/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7"], "fiches/images/40_qgd_be7/verso.png")

# Fiche 41 : Castle
print("\n=== Fiche 41 : QGD Castle ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3"], "fiches/images/41_qgd_castle/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O"], "fiches/images/41_qgd_castle/verso.png")

# Fiche 42 : Nbd7
print("\n=== Fiche 42 : QGD Nbd7 ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3"], "fiches/images/42_qgd_nbd7/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7"], "fiches/images/42_qgd_nbd7/verso.png")

# Fiche 43 : Plan central
print("\n=== Fiche 43 : Plan central ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7"], "fiches/images/43_qgd_plan_central/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7", "Rc1", "c6", "Bd3", "dxc4", "Bxc4", "Nd5"], "fiches/images/43_qgd_plan_central/verso.png")

# Fiche 44 : Fou c8
print("\n=== Fiche 44 : Fou c8 ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7"], "fiches/images/44_qgd_fou_c8/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7", "Rc1", "c6", "Bd3", "dxc4", "Bxc4", "b6"], "fiches/images/44_qgd_fou_c8/verso.png")

# Fiche 45 : Variante calme
print("\n=== Fiche 45 : Variante calme ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Nf3"], "fiches/images/45_qgd_variante_calme/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Nf3", "Be7", "Bg5", "O-O"], "fiches/images/45_qgd_variante_calme/verso.png")

# Fiche 46 : Échange
print("\n=== Fiche 46 : Échange ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "cxd5"], "fiches/images/46_qgd_echange/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "cxd5", "exd5"], "fiches/images/46_qgd_echange/verso.png")

# Fiche 47 : Rc1
print("\n=== Fiche 47 : Rc1 ===")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7", "Rc1"], "fiches/images/47_qgd_rc1/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7", "Rc1", "c6"], "fiches/images/47_qgd_rc1/verso.png")

# Fiche 48 : Séquence complète
print("\n=== Fiche 48 : Séquence complète ===")
download_board_image([], "fiches/images/48_qgd_sequence/recto.png")
download_board_image(["d4", "d5", "c4", "e6", "Nc3", "Nf6", "Bg5", "Be7", "e3", "O-O", "Nf3", "Nbd7", "Rc1", "c6"], "fiches/images/48_qgd_sequence/verso.png")

print("\n✓ Toutes les images du Queen's Gambit Declined ont été générées !")
