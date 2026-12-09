# Révisions russe A2

Site de révision pour le cours de russe langue étrangère (niveau A2) : oral sur cinq thèmes et contrôle écrit du 15 décembre 2026.

Le site tient en trois fichiers : `index.html` (la page), `data.js` (questions, phrases, QCM, cartes) et `dico.json` (le dictionnaire). Il faut le servir par HTTP (GitHub Pages sur la branche `main`, ou `python3 -m http.server`), car le dictionnaire est chargé avec `fetch`.

Onglets :
- **Plan** : programme jour par jour jusqu'à l'écrit, avec compte à rebours ;
- **Oral** : les 50 questions des 5 thèmes, traduction, exemple de réponse, point de grammaire, cadre pour écrire sa réponse, tirage au sort chronométré ;
- **Fiches** : grammaire des cours 1 à 9 (prépositionnel, свой, accusatif, direction, verbes de position, accusatif de temps), chacune avec un générateur d'exercices aléatoires (réponse écrite ou à choix, exceptions signalées dans la correction) ;
- **QCM** : environ 70 questions corrigées par notion, un test blanc de 20 questions, et « Mes erreurs », qu'on enrichit depuis tout le site (mot touché, carte retournée, mauvaise réponse) ;
- **Traductions** : phrases des cours et de la séance de révision du 8 décembre, avec correction ;
- **Dates** : entraînement à « в … году » ;
- **Cartes** : répétition espacée façon Anki (phrases du 8 décembre, grammaire, questions d'oral, vocabulaire, mots ajoutés), avec export texte pour Anki ;
- **Dico** : les quelque 600 mots du site avec genre et traduction.

Partout sur le site, toucher un mot russe affiche sa traduction, son genre et le cas employé dans la phrase.

## Reconstruire le dictionnaire

Après une modification de `index.html` ou `data.js` :

```
pip install natasha pymorphy2 playwright && playwright install chromium
python3 build/glosses_src.py      # traductions → build/glosses.json
python3 build/build_dico.py .     # analyse → dico.json, liste des mots sans traduction dans build/missing.txt
python3 build/build_gen.py .      # tables de déclinaison des générateurs → gen.js
```

L'analyse morphologique en contexte vient de [Natasha](https://github.com/natasha/natasha), vérifiée par pymorphy2 ; les traductions sont écrites à la main dans `build/glosses_src.py`.

Les réponses écrites et la progression sont gardées dans le navigateur (localStorage).
