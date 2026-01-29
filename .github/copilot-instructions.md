# Instructions Copilot - Chess Anki

## Projet
Générateur de fiches Anki pour l'apprentissage d'un répertoire d'ouvertures aux échecs.

## API chessboardimage.com

### Format URL correct
- URL: `https://chessboardimage.com/{FEN_POSITION}.png`
- Utiliser **UNIQUEMENT** la partie position du FEN (avant le premier espace)
- Ne PAS utiliser d'underscores `_` dans l'URL
- Les slashes `/` du FEN sont utilisés directement dans l'URL

### Exemple valide
```
FEN complet: r1bq1rk1/pppp1ppp/2n2n2/2b1p3/2B1P3/2PP1N2/PP3PPP/RNBQ1RK1 b - - 0 6
FEN position: r1bq1rk1/pppp1ppp/2n2n2/2b1p3/2B1P3/2PP1N2/PP3PPP/RNBQ1RK1
URL: https://chessboardimage.com/r1bq1rk1/pppp1ppp/2n2n2/2b1p3/2B1P3/2PP1N2/PP3PPP/RNBQ1RK1.png
```

### ❌ Erreurs à éviter
- Ne PAS créer des FEN manuellement → utiliser `python-chess` pour générer les positions
- Ne PAS remplacer les espaces par des underscores dans l'URL
- Ne PAS inclure les métadonnées du FEN (tour de jeu, droits de roque, etc.) dans l'URL

### ✅ Méthode recommandée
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


## Package Anki (genanki)

### Format des cartes
- **Modèle simple** : 2 champs uniquement (Recto, Verso)
- **Pas de styles complexes** : Texte noir, police Arial standard
- **Images intégrées** : Utiliser `<img src="nom_fichier.png">` dans le HTML des champs

### Nommage des fichiers média
- ❌ Toutes les images nommées "recto.png" → conflit dans le package
- ✅ Noms uniques : `{fiche_id}_recto.png`, `{fiche_id}_verso.png`
- Créer des copies temporaires avec noms uniques avant packaging

### Exemple de génération
```python
import genanki

model = genanki.Model(
    1607392321,
    'Chess Simple',
    fields=[{'name': 'Recto'}, {'name': 'Verso'}],
    templates=[{
        'name': 'Card',
        'qfmt': '{{Recto}}',
        'afmt': '{{Recto}}<hr>{{Verso}}',
    }],
    css='.card { color: black; text-align: center; }'
)

# Images intégrées dans les champs HTML
recto_html = f'Position après e4<br><img src="01_recto.png">'
verso_html = f'1.e4<br><img src="01_verso.png">'

note = genanki.Note(model=model, fields=[recto_html, verso_html])
```

## Structure des fiches texte

Format standardisé :
```
[NOM OUVERTURE - COULEUR]
RECTO:
{description/question}
VERSO:
{coup/réponse}
```

Exemple :
```
[GIUOCO PIANO - BLANCS]
RECTO:
Premier coup classique avec les blancs
VERSO:
1.e4
```
## SSL Certificate
- L'API chessboardimage.com peut avoir des problèmes de certificat SSL
- Utiliser `requests.get(url, verify=False)` si nécessaire
