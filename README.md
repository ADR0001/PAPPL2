# PAPPL - Application de mesure de porosite

PAPPL est une application Python avec interface graphique Tkinter permettant de calculer une porosite par la methode d'Archimede. Elle s'appuie sur une base PostgreSQL pour stocker les liquides, materiaux, elements chimiques et compositions de materiaux, puis peut generer un rapport PDF et exporter les donnees en fichiers Excel.

## Fonctionnalites

- Calcul de porosite avec ou sans substrat.
- Selection d'un liquide et de sa temperature depuis la base de donnees.
- Selection ou ajout de materiaux et d'elements chimiques.
- Modification des donnees des liquides, materiaux et elements.
- Export des tables de reference vers des fichiers `.xlsx`.
- Generation d'un rapport PDF avec logos, contexte, resultats, composition et annexe.

## Structure du projet

```text
.
|-- interface.py            # Point d'entree de l'application Tkinter
|-- classes_pappl.py        # Connexion PostgreSQL, modeles metier, calculs, rapports PDF
|-- ECN.png                 # Logo utilise dans les rapports
|-- GEM.png                 # Logo utilise dans les rapports
`-- Forest-ttk-theme-...    # Theme graphique ttk Forest
```

## Prerequis

- Python 3.x.
- PostgreSQL accessible en local ou a distance.
- Les bibliotheques Python suivantes :

```bash
pip install numpy pandas psycopg2 reportlab ttkthemes openpyxl
```

`tkinter` est generalement fourni avec Python. Si ce n'est pas le cas, installez-le via votre gestionnaire de paquets systeme.

## Base de donnees

L'application se connecte a PostgreSQL avec les parametres actuellement definis dans `classes_pappl.py` :

- base : `postgres`
- utilisateur : `postgres`
- mot de passe : `123`
- port : `5432`
- hote : demande au demarrage ou detecte automatiquement selon le mode choisi

Les tables utilisees par le code sont :

- `liquide`
- `material`
- `element`
- `materialcomposition`

Avant de lancer l'application, assurez-vous que ces tables existent et contiennent les donnees necessaires, notamment les liquides et les temperatures disponibles.

## Lancement

Depuis le dossier racine du projet :

```bash
python interface.py
```

Au demarrage, le programme demande dans la console si l'application est utilisee en local ou a distance :

- tapez `1` pour une utilisation locale ;
- tapez `0` pour saisir l'adresse IP de la machine qui heberge PostgreSQL.

L'interface graphique s'ouvre ensuite en plein ecran.

## Utilisation

Depuis l'ecran principal, trois actions sont disponibles :

- `Calculer Porosite` : saisie des masses, choix du liquide, choix du materiau et calcul de porosite.
- `Modifier la Base de Donnees` : ajout ou mise a jour de liquides, materiaux, elements chimiques et compositions.
- `Exporter la Base de Donnees` : export des tables vers des fichiers Excel dans le dossier choisi.

Lors d'un calcul, l'application peut aussi generer un rapport PDF. Le fichier est enregistre dans le dossier selectionne avec un nom de type :

```text
rapport_<numero_piece>_<nom_projet>.pdf
```

## Exports Excel

Les exports crees par l'application portent les noms suivants :

- `liquides.xlsx`
- `materiaux.xlsx`
- `elements_chimiques.xlsx`
- `composition_materiaux.xlsx`

## Remarques

- Le chemin du theme Forest est relatif au dossier du projet. Conservez donc le dossier `Forest-ttk-theme-...` a cote de `interface.py`.
- Les identifiants PostgreSQL sont ecrits en dur dans le code. Pour une utilisation en production, il est preferable de les externaliser dans des variables d'environnement ou un fichier de configuration non versionne.
- Plusieurs messages de l'interface supposent que les donnees de reference existent deja dans PostgreSQL.
