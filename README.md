# Tôlerie Façade — générateur de pièces (PDF → DXF / STEP)

Outil d'aide au dessin pour pièces de façade à section constante
(couvertines, tablettes, bavettes, cornières, profils Z/U…).

À partir d'un plan PDF client (vectoriel), l'outil aide à produire :
- le **DXF de découpe** (flan déplié, lignes de pli, trous/oblongs/découpes) ;
- le **STEP 3D** (profil plié extrudé sur la longueur) — optionnel.

Les **pertes au pli** sont calculées d'après la table maison
(`aide_pour_dessinateur.xlsx`, feuille « tableau facteur K et déduction »),
extraite en `data/table_pliage.json`.

## Règles maison

- **DXF** : toujours R12 (AC1009), unités mm, contours en polylignes fermées,
  plus une version de secours `_lignes` (LINE + ARC seuls) — sinon Bysoft ne les ouvre pas.
- **STEP** : rayon intérieur = épaisseur, rayon extérieur = 2 × épaisseur.
- **Rangées de perçages** : les cotes des plans sont souvent arrondies, le total
  « bord + n × pas + bord » ne joue pas toujours. La pièce est faite à la **cote
  extérieure**, les distances au bord sont gardées et le **pas est toujours réparti**
  exactement entre le premier et le dernier trou (écart signalé dans l'appli).

## Structure

```
moteur/        logique métier (table de pliage, dépliage, DXF, STEP, génération)
app/           application web locale (Flask) — forme A
data/          table de pliage (JSON). L'Excel brut N'EST PAS versionné.
```

## Application autonome Windows (sans rien installer)

Une version `.exe` prête à l'emploi est compilée automatiquement et publiée dans
la page **Releases** du dépôt. Télécharger `TolerieFacade-windows.zip`, décompresser,
puis double-cliquer **`TolerieFacade.exe`** — rien d'autre à installer.
Pour la table de pliage à jour, déposer `aide_pour_dessinateur.xlsx` dans le dossier `data`
à côté de l'exe.

## Installation par le code (développement, ou si pas d'exe)

Le plus simple :
1. Installer **Python** depuis https://www.python.org/downloads/ (cocher *Add Python to PATH*).
2. Sur la page GitHub du projet : bouton vert **Code → Download ZIP**, puis décompresser.
3. Déposer le fichier maison **`aide_pour_dessinateur.xlsx`** dans le dossier **`data/`**.
4. **Double-cliquer sur `demarrer_windows.bat`** → le navigateur s'ouvre sur l'appli.

En ligne de commande (équivalent) :

```bash
pip install -r requirements.txt
python -m app.serveur
```

Sans l'Excel dans `data/`, l'appli utilise la table figée `data/table_pliage.json`.

## ⚠️ Sécurité / confidentialité

Ne **jamais** committer :
- `aide_pour_dessinateur.xlsx` — contient des identifiants/mots de passe
  fournisseurs et clients en clair (feuille « Compte client et fournisseur ») ;
- les PDF clients — propriété des clients.

Ces fichiers sont exclus par `.gitignore`. Le dépôt doit rester **privé**.

## Avancement

- [x] 1. Moteur de pliage (lecture table + déduction + dépliage) — testé
- [x] 3. Générateur DXF (contour + plis + trous + découpes) — testé
- [x] 4. Générateur STEP (extrusion du profil plié, rayons de pli) — testé
- [x] 5. Application web locale (formulaire, aperçus, génération) — testé
- [~] 2. Lecture PDF (cartouche OK ; géométrie de coupe + perçages à faire)
- [ ] 6. Pont SolidWorks (optionnel, sur PC Windows)
