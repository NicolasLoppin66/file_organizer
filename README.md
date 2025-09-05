# Organisateur de fichiers

Ce projet Python organise automatiquement les fichiers dans le dossier "Documents" de l'utilisateur en les déplaçant dans des sous-dossiers selon leur extension.

## Fonctionnement du code

Le script `main.py` :

1. Définit le dossier cible comme étant "Documents" dans le répertoire utilisateur.
2. Crée un dictionnaire associant chaque extension de fichier à un type de dossier (Images, Videos, Documents, Music).
3. Parcourt tous les fichiers du dossier "Documents".
4. Pour chaque fichier :
   - Vérifie son extension.
   - Si l'extension est reconnue, crée le dossier correspondant (si nécessaire) et déplace le fichier dedans.
   - Affiche un message pour chaque fichier déplacé ou ignoré.
5. Affiche un message final lorsque l'organisation est terminée.

## Exemple d'extensions gérées

- Images : `.jpg`, `.png`, `.gif`
- Vidéos : `.mp4`, `.mov`
- Documents : `.doc`, `.pdf`, `.txt`
- Musique : `.mp3`, `.wav`

## Utilisation

1. Placez le script dans n'importe quel dossier.
2. Exécutez-le avec Python :
   ```powershell
   python main.py
   ```
3. Les fichiers du dossier "Documents" seront automatiquement triés dans des sous-dossiers selon leur type.

## Remarques

- Les fichiers dont l'extension n'est pas reconnue sont ignorés.
- Les dossiers déjà présents dans "Documents" sont ignorés.

---

### Explication du code

Le script utilise les modules `os` et `shutil` pour manipuler les fichiers et dossiers. Il vérifie chaque fichier, détermine son type grâce à son extension, puis le déplace dans le dossier approprié. Les messages affichés permettent de suivre le déroulement du tri.
