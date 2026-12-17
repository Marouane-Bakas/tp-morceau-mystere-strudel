# TP : Le morceau mystère avec Strudel

Ce dépôt contient mon rendu pour le TP Strudel composé de deux parties : la reconstruction progressive du morceau mystère et la création d'un générateur aléatoire de morceaux en Python.

## Structure du dépôt

```text
.
├── morceau-mystere.js   # Partie 1 : morceau mystère complet (28 pistes)
├── generateur.py        # Partie 2 : script Python de génération aléatoire
├── morceau-genere.js    # Exemple de morceau généré par generateur.py
└── README.md
```

---

## Partie 1 : Le morceau mystère (`morceau-mystere.js`)

Reconstruction progressive du morceau à `114 BPM` (`setcpm(114/4)`) avec les pistes suivantes avant intégration dans l'arrangement complet de 28 pistes :

- **Grosse caisse (`kick`)** : 1 mesure de silence suivie de 99 mesures à 4 frappes régulières (`<~ [bd!4]!99>`).
- **Caisse claire (`snareMotifs`)** : alternance de deux motifs `A` et `B` avec gestion des silences (`~`), subdivisions (`[]`) et répétitions (`!`).
- **Charleston fermé (`pedal_hatMotifs`)** : alternance entre un motif de 3 frappes (`A`) et un motif de 4 frappes (`B`).
- **Basse (`bassMotifs`)** : 4 motifs (`A`, `B`, `C`, `D`) de 16 quarts de temps chacun joués avec `gm_synth_bass_2`.
- **Piano électrique (`epiano2Motifs`)** : 2 motifs d'accords avec gestion des durées (`@`) sur 16 quarts de temps joués avec `gm_epiano2`.

### Écouter le morceau
1. Ouvrir [Strudel](https://strudel.cc/).
2. Copier l'intégralité du fichier `morceau-mystere.js` dans l'éditeur.
3. Lancer la lecture 

---

## Partie 2 : Générateur de musique aléatoire (`generateur.py`)

Programme écrit en **Python 3** (sans dépendance externe, uniquement les modules standards `random` et `pathlib`) qui génère un nouveau morceau Strudel différent à chaque exécution et l'enregistre dans `morceau-genere.js`.

### Fonctionnement de l'algorithme
- **Tempo aléatoire** : choisi entre `95` et `136 BPM`.
- **Choix des instruments** : sélection aléatoire d'un kit de batterie (`bd/sd/hh/cp`, `tr808`, `tr909`, `linndrum`), d'une basse, d'un piano, d'un instrument mélodique et d'un effet sonore ponctuel.
- **Cohérence harmonique** : tirage aléatoire d'une tonalité (*Do majeur*, *La mineur*, *Fa majeur* ou *Ré mineur*) et d'une progression de 4 accords partagée entre la basse, le piano et la mélodie.
- **Percussions avec variations** : génération d'un motif principal `A` puis d'une variation `B` (fills en fin de mesure).
- **Basse probabiliste** : génération sur 16 quarts de temps en privilégiant la fondamentale et la quinte sur les temps forts, avec compactage automatique des répétitions via `!`.
- **Piano avec accords et durées** : génération de motifs d'accords dont les durées (`@`) et silences totalisent exactement 16 quarts de temps.
- **Assemblage** : regroupement de toutes les pistes synchronisées dans un `stack()` prêt à être joué dans Strudel.

### Exécuter le générateur

```bash
python generateur.py
```
*(Selon votre système, utilisez `py generateur.py` sur Windows ou `python3 generateur.py` sur macOS/Linux.)*

Le script crée (ou met à jour) automatiquement `morceau-genere.js` dans le même dossier. Il suffit ensuite d'en copier le contenu dans [Strudel](https://strudel.cc/) pour écouter le résultat.