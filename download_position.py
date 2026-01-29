import requests
import chess

# Créer la position en jouant les coups
board = chess.Board()
moves = ["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "d3", "Nf6", "O-O", "O-O", "c3"]

for move in moves:
    board.push_san(move)

fen_complet = board.fen()
# Prendre seulement la partie position du FEN (avant le premier espace)
fen_position = fen_complet.split()[0]

print(f"FEN position: {fen_position}")

url = f"https://chessboardimage.com/{fen_position}.png"
print(f"URL: {url}")

response = requests.get(url, verify=False)
if response.status_code == 200:
    with open("giuoco_piano_position.png", "wb") as f:
        f.write(response.content)
    print("Image sauvegardée : giuoco_piano_position.png")
else:
    print(f"Erreur : {response.status_code}")
