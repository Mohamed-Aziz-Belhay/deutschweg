# DeutschWeg

Application d'entraînement à l'allemand A1, A2 et B1.1 (format inspiré de telc) : Angular + FastAPI.
Exercices originaux, sans lien avec telc gGmbH.

## Lancer sur votre PC (le plus simple)

Installer Python 3.11 ou plus (python.org, cocher « Add to PATH »), dézipper, puis :

- Windows : double-cliquer sur `start-windows.bat`
- Mac ou Linux : `python3 run.py`

Ouvrir ensuite http://localhost:8000. Le premier démarrage installe les bibliothèques (internet nécessaire).
Pour l'IA (tuteur, résumé, correction), mettre la clé Groq dans `backend/.env` (`LLM_API_KEY=`), puis relancer.

**Mot de passe oublié en local** : le lien s'affiche dans la fenêtre noire (terminal), sauf si Brevo est configuré.

## Sur smartphone

- **Même Wi-Fi que le PC** : `start-windows.bat --phone` (ou `python3 run.py --phone`), puis ouvrir sur le téléphone
  l'adresse affichée. Autoriser Python dans le pare-feu (réseau privé). La dictée au micro ne marche pas en http.
  Ne pas utiliser ce mode sur un Wi-Fi public.
- **Une fois en ligne** (https) : ouvrir le site, puis « Ajouter à l'écran d'accueil » (Android : menu de Chrome ;
  iPhone : bouton Partager de Safari). Il n'y a pas de mode hors connexion.

## Modifier le code

    cd backend && pip install -r requirements.txt pytest && python -m pytest
    cd frontend && npm ci && npm start          # http://localhost:4200, avec le back sur le port 8000
    npm run build                               # puis copier dist/frontend/browser vers backend/static

## Mettre en ligne (gratuit)

1. Créer une base PostgreSQL gratuite sur neon.tech et copier son URL de connexion.
2. Pousser ce dossier dans un dépôt GitHub.
3. Sur render.com : New > Blueprint, choisir le dépôt (`render.yaml` est lu automatiquement).
4. Saisir `DATABASE_URL` (Neon), `LLM_API_KEY` (Groq) et, si vous en avez une, `DEEPL_API_KEY`.
5. Mot de passe oublié : créer un compte gratuit sur brevo.com, vérifier votre adresse d'expéditeur,
   puis saisir `BREVO_API_KEY` et `MAIL_FROM`.

Le service gratuit Render s'endort après 15 minutes sans visite : le premier chargement prend alors environ une minute.
Ne pas utiliser SQLite en ligne : les fichiers sont effacés à chaque redémarrage.

## Structure et extension

    backend/app/content/     exercices (a1*.py, a2*.py, b11.py) ; format expliqué dans dsl.py
    backend/app/routers/     account, learning, cards, tools
    backend/app/ai.py        chatbot, correction, traduction
    frontend/src/app/components/  un dossier par composant (ts, html, css)
    frontend/src/app/core/   API, authentification, traductions FR/EN

- **Ajouter un exercice** : ajouter une ligne dans le fichier du niveau, avec un identifiant unique généré par la liste.
  Ajouter à la fin d'une liste, pour garder les identifiants existants.
- **Ajouter B1.2** : créer `content/b12.py`, l'inscrire dans `content/__init__.py`, puis autoriser `B1.2`
  dans `Goal` (`routers/account.py`) et dans `components/dashboard/`.
- **Changer d'IA** : `LLM_BASE_URL` et `LLM_MODEL` (tout service compatible OpenAI).

## Limites connues

- Exercices originaux, non relus par un enseignant et non officiels. Le test B1.1 est interne : telc n'a pas d'examen B1.1.
- Les examens blancs sont plus courts que les vrais.
- Hören utilise la voix du navigateur ; la dictée dépend du navigateur (Chrome conseillé) et ne juge pas la prononciation.
- La correction IA est indicative. Sans IA, Schreiben et Sprechen sont auto-évalués.
- Pas de migrations de base de données : après un changement de tables, il faut une base neuve.
  Si vous avez lancé la première version, supprimez `deutschweg.db`.
