# Historique de développement - Chess Anki

## Date de création
29 janvier 2026

## Objectif
Créer un répertoire complet d'ouvertures aux échecs avec fiches Anki illustrées pour atteindre 1200-1400 Elo.

## Vue d'ensemble

**48 fiches créées** couvrant 3 ouvertures :
- **Giuoco Piano (fiches 1-24)** : Ouverture principale avec les blancs après 1.e4 e5
- **Défense Française (fiches 25-36)** : Défense contre 1.e4
- **Queen's Gambit Declined (fiches 37-48)** : Défense contre 1.d4

**96 images générées** (recto/verso pour chaque fiche)

**Package Anki importable** : chess_opening_repertoire.apkg

## Étapes réalisées

### 1. Génération d'image d'échecs avec API chessboardimage.com

**Problème initial** : Nombreuses erreurs avec le format FEN et l'URL de l'API

**Solution trouvée** :
- Utiliser `python-chess` pour générer les positions FEN correctes
- Extraire UNIQUEMENT la partie position du FEN (avant le premier espace)
- NE PAS utiliser d'underscores dans l'URL
- Format correct : `https://chessboardimage.com/{FEN_POSITION}.png`

**Code final** :
```python
import chess

board = chess.Board()
moves = ["e4", "e5", "Nf3", "Nc6"]
for move in moves:
    board.push_san(move)

fen_complet = board.fen()
fen_position = fen_complet.split()[0]  # Seulement la partie position
url = f"https://chessboardimage.com/{fen_position}.png"
```

**Note SSL** : L'API a des problèmes de certificat → utiliser `requests.get(url, verify=False)`

### 2. Documentation des erreurs

Création de `.github/copilot-instructions.md` pour documenter :
- Le format correct des URLs pour l'API
- Les erreurs à éviter (underscores, FEN complet, etc.)
- La méthode recommandée avec python-chess

### 3. Création des fiches texte

12 fiches créées dans `fiches/txt/` avec format RECTO/VERSO :

**Fiches 1-6** : Séquence progressive de coups
- 01 : Premier coup (e4)
- 02 : Cavalier roi (Nf3)
- 03 : Fou roi (Bc4)
- 04 : Pion d3
- 05 : Roque (O-O)
- 06 : Préparation d4 (c3)

**Fiches 7-12** : Compréhension et plans
- 07 : Séquence complète
- 08 : Plan d4 (attaque du centre)
- 09 : Réaction Na5 (Bb3)
- 10 : Développement fou cases blanches
- 11 : Pourquoi d3
- 12 : Ordre du roque

### 4. Génération automatique des images

Script `generate_all_images.py` créé pour :
- Générer toutes les positions avec python-chess chessboardimage.com
├── fiches/
│   ├── txt/                          # 48 fichiers texte RECTO/VERSO
│   └── images/                       # 48 dossiers avec recto.png & verso.png
├── download_position.py              # Script test initial
├── generate_all_images.py            # Génération fiches 1-12 (Giuoco Piano)
├── generate_images_13_24.py          # Génération fiches 13-24 (Giuoco Piano avancé)
├── generate_images_25_36.py          # Génération fiches 25-36 (Défense Française)
├── generate_images_37_48.py          # Génération fiches 37-48 (Queen's Gambit)
├── generate_anki_deck.py             # Création du package .apkg
├── README.md                          # Documentation du répertoire
└── HISTORIQUE.md                 genanki
```

## Utilisation

### Générer toutes les images
```bash
python generate_all_images.py        # Fiches 1-12
python generate_images_13_24.py      # Fiches 13-24
python generate_images_25_36.py      # Fiches 25-36
python generate_images_37_48.py      # Fiches 37-48
```

### Créer le package Anki
```bash
python generate_anki_deck.py         # Génère chess_opening_repertoire.apkg
```

### Importer dans Anki
1. Ouvrir Anki
2. Fichier > Importer
3. Sélectionner chess_opening_repertoire.apkg

## Répertoire d'ouvertures complet

### Avec les blancs
**Giuoco Piano** (1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5)
- Fiches 1-6 : Séquence progressive de base
- Fiches 7-12 : Plans et compréhension
- Fiches 13-24 : Variantes avancées et pièges

**Plan principal** : c3 → d4 pour attaquer le centre

### Avec les noirs
**Défense Française** contre 1.e4
- Fiches 25-36
- Ligne principale : 1.e4 e6 2.d4 d5 3.Nc3 Nf6 4.Bg5 Be7
- Concepts : Chaîne de pions, fou c8, percée c5

**Queen's Gambit Declined** contre 1.d4
- Fiches 37-48
### API chessboardimage.com
1. ❌ `fen.replace(" ", "_")` → ✅ `fen.split()[0]`
2. ❌ FEN complet dans l'URL → ✅ Seulement la partie position
3. ❌ Tentative de roquer sans pièce développée → ✅ Séquence correcte des coups
4. ❌ Génération manuelle de FEN → ✅ Utilisation de python-chess

### Package Anki
1. ❌ Images toutes nommées recto.png/verso.png → ✅ Noms uniques par fiche
2. ❌ Images dans champs séparés → ✅ Images intégrées dans le HTML
3. ❌ Texte avec couleurs et styles → ✅ Format simple noir sur blanc
4. ❌ Multiples champs (Opening, Question, etc.) → ✅ Seulement Recto/Verso

## Prochaines étapes possibles

- **Défense Sicilienne** : Réponse à 1.e4 c5 avec les blancs
- **Gambit du Roi** : Contre 1.e4 e5 2.f4
- **Variantes latérales** : Contre d6, Bc5 différé dans le Giuoco
- **Défense Caro-Kann** : Alternative à la Française contre 1.e4
- **Audio** : Ajouter prononciation des coups en notation algébrique
2. Nf3 Nc6
3. Bc4 Bc5
4. d3 Nf6
5. O-O O-O
6. c3
```

**Plan** : c3 → d4 pour attaquer le centre

## Erreurs corrigées durant le développement

1. ❌ `fen.replace(" ", "_")` → ✅ `fen.split()[0]`
2. ❌ FEN complet dans l'URL → ✅ Seulement la partie position
3. ❌ Tentative de roquer sans pièce développée → ✅ Séquence correcte des coups
4. ❌ Génération manuelle de FEN → ✅ Utilisation de python-chess

## Prochaines étapes possibles

- Import dans Anki
- Ajout de variantes (Attaque Max Lange, etc.)
- Annotations sur les images
- Quiz interactif
