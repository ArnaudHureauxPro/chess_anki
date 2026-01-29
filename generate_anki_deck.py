import genanki
import os
import shutil

# Créer un dossier temporaire pour les images avec noms uniques
if os.path.exists('temp_media'):
    shutil.rmtree('temp_media')
os.makedirs('temp_media')

# Créer un modèle de carte Anki simple
chess_model = genanki.Model(
    1607392321,
    'Chess Simple',
    fields=[
        {'name': 'Recto'},
        {'name': 'Verso'},
    ],
    templates=[
        {
            'name': 'Card',
            'qfmt': '{{Recto}}',
            'afmt': '{{Recto}}<hr>{{Verso}}',
        },
    ],
    css='''
        .card {
            font-family: arial;
            font-size: 20px;
            text-align: center;
            color: black;
            background-color: white;
        }
        img {
            max-width: 400px;
            margin: 10px auto;
            display: block;
        }
    '''
)

# Créer le deck
chess_deck = genanki.Deck(
    2059400110,
    'Répertoire d\'Ouvertures aux Échecs'
)

# Liste pour stocker les fichiers média
media_files = []

def parse_fiche(file_path):
    """Parse un fichier texte de fiche"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.strip().split('\n')
    opening = lines[0].strip('[]')
    
    recto_idx = next(i for i, line in enumerate(lines) if line.startswith('RECTO:'))
    verso_idx = next(i for i, line in enumerate(lines) if line.startswith('VERSO:'))
    
    recto = '\n'.join(lines[recto_idx+1:verso_idx]).strip()
    verso = '\n'.join(lines[verso_idx+1:]).strip()
    
    return opening, recto, verso

# Parcourir toutes les fiches
for i in range(1, 49):
    # Trouver le fichier texte correspondant
    txt_files = [f for f in os.listdir('fiches/txt') if f.startswith(f'{i:02d}_') or f.startswith(f'{i}_')]
    
    if not txt_files:
        print(f"⚠️ Fichier texte non trouvé pour la fiche {i}")
        continue
    
    txt_file = txt_files[0]
    txt_path = f'fiches/txt/{txt_file}'
    
    # Parse le fichier texte
    try:
        opening, recto, verso = parse_fiche(txt_path)
    except Exception as e:
        print(f"⚠️ Erreur parsing fiche {i}: {e}")
        continue
    
    # Trouver les images correspondantes
    img_dirs = [d for d in os.listdir('fiches/images') if d.startswith(f'{i:02d}_') or d.startswith(f'{i}_')]
    
    if not img_dirs:
        print(f"⚠️ Images non trouvées pour la fiche {i}")
        continue
    
    img_dir = img_dirs[0]
    recto_img_path = f'fiches/images/{img_dir}/recto.png'
    verso_img_path = f'fiches/images/{img_dir}/verso.png'
    
    # Vérifier que les images existent
    if not os.path.exists(recto_img_path) or not os.path.exists(verso_img_path):
        print(f"⚠️ Images manquantes pour la fiche {i}")
        continue
    
    # Créer des copies avec des noms uniques
    recto_img_name = f'{img_dir}_recto.png'
    verso_img_name = f'{img_dir}_verso.png'
    
    recto_copy = f'temp_media/{recto_img_name}'
    verso_copy = f'temp_media/{verso_img_name}'
    
    shutil.copy2(recto_img_path, recto_copy)
    shutil.copy2(verso_img_path, verso_copy)
    
    # Ajouter les fichiers média
    media_files.append(recto_copy)
    media_files.append(verso_copy)
    
    # Créer le HTML avec les images intégrées
    recto_html = f'{recto}<br><img src="{recto_img_name}">'
    verso_html = f'{verso}<br><img src="{verso_img_name}">'
    
    # Créer la note Anki
    note = genanki.Note(
        model=chess_model,
        fields=[recto_html, verso_html]
    )
    
    chess_deck.add_note(note)
    print(f"✓ Fiche {i} ajoutée: {opening}")

# Créer le package avec les médias
package = genanki.Package(chess_deck)
package.media_files = media_files

# Sauvegarder le fichier .apkg
output_file = 'chess_opening_repertoire.apkg'
package.write_to_file(output_file)

print(f"\n✅ Package Anki créé: {output_file}")
print(f"📦 {len(chess_deck.notes)} cartes générées")
print(f"🖼️  {len(media_files)} images incluses")
print(f"\nPour importer dans Anki:")
print(f"1. Ouvrir Anki")
print(f"2. Fichier > Importer")
print(f"3. Sélectionner {output_file}")

# Nettoyer le dossier temporaire
shutil.rmtree('temp_media')
print(f"\n🧹 Dossier temporaire nettoyé")
