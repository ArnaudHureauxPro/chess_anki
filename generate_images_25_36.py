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

# Fiche 25 : e6
print("\n=== Fiche 25 : Française e6 ===")
download_board_image(["e4"], "fiches/images/25_francaise_e6/recto.png")
download_board_image(["e4", "e6"], "fiches/images/25_francaise_e6/verso.png")

# Fiche 26 : d5
print("\n=== Fiche 26 : Française d5 ===")
download_board_image(["e4", "e6", "d4"], "fiches/images/26_francaise_d5/recto.png")
download_board_image(["e4", "e6", "d4", "d5"], "fiches/images/26_francaise_d5/verso.png")

# Fiche 27 : Nf6
print("\n=== Fiche 27 : Française Nf6 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3"], "fiches/images/27_francaise_nf6/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6"], "fiches/images/27_francaise_nf6/verso.png")

# Fiche 28 : Be7
print("\n=== Fiche 28 : Française Be7 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5"], "fiches/images/28_francaise_be7/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7"], "fiches/images/28_francaise_be7/verso.png")

# Fiche 29 : Nfd7
print("\n=== Fiche 29 : Française Nfd7 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5"], "fiches/images/29_francaise_nfd7/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7"], "fiches/images/29_francaise_nfd7/verso.png")

# Fiche 30 : Qxe7
print("\n=== Fiche 30 : Française Qxe7 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7"], "fiches/images/30_francaise_qxe7/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7"], "fiches/images/30_francaise_qxe7/verso.png")

# Fiche 31 : Plan c5
print("\n=== Fiche 31 : Plan c5 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7"], "fiches/images/31_francaise_plan_c5/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7", "f4", "c5"], "fiches/images/31_francaise_plan_c5/verso.png")

# Fiche 32 : Variante d'échange
print("\n=== Fiche 32 : Variante d'échange ===")
download_board_image(["e4", "e6", "d4", "d5", "exd5"], "fiches/images/32_francaise_echange/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "exd5", "exd5"], "fiches/images/32_francaise_echange/verso.png")

# Fiche 33 : Variante Tarrasch
print("\n=== Fiche 33 : Variante Tarrasch ===")
download_board_image(["e4", "e6", "d4", "d5", "Nd2"], "fiches/images/33_francaise_tarrasch/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nd2", "Nf6"], "fiches/images/33_francaise_tarrasch/verso.png")

# Fiche 34 : Fou c8
print("\n=== Fiche 34 : Fou c8 ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7"], "fiches/images/34_francaise_fou_c8/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7", "f4", "c5", "Nf3", "Nc6", "Be2", "cxd4", "Nxd4", "Nxd4", "Qxd4", "b6"], "fiches/images/34_francaise_fou_c8/verso.png")

# Fiche 35 : Roque
print("\n=== Fiche 35 : Roque ===")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7", "f4", "c5", "Nf3", "Nc6"], "fiches/images/35_francaise_roque/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7", "f4", "c5", "Nf3", "Nc6", "Be2", "O-O"], "fiches/images/35_francaise_roque/verso.png")

# Fiche 36 : Séquence complète
print("\n=== Fiche 36 : Séquence complète ===")
download_board_image([], "fiches/images/36_francaise_sequence/recto.png")
download_board_image(["e4", "e6", "d4", "d5", "Nc3", "Nf6", "Bg5", "Be7", "e5", "Nfd7", "Bxe7", "Qxe7", "f4", "c5"], "fiches/images/36_francaise_sequence/verso.png")

print("\n✓ Toutes les images de la Défense Française ont été générées !")
