# gitops-modele

Modèle de site mis en ligne par [plateforme-gitops](https://github.com/dimitricl/plateforme-gitops) : un `git push` sur
`main` contrôle, construit et déploie.

## Créer un site

1. Bouton **Use this template**, dépôt public. Rien à renommer : l'image prend le nom du dépôt.
2. Mettre le site dans `public/`, puis `git push`. La CI crée l'image et la branche `production`.
3. Dans plateforme-gitops, une seule fois : `scripts/new-project NOM ADRESSE PROPRIETAIRE/DEPOT`, puis suivre les étapes affichées.

## Fichiers

| Fichier | Rôle |
|---|---|
| `public/` | Le site |
| `app.py`, `test_app.py` | Le serveur web, ses en-têtes de sécurité et ses tests |
| `Dockerfile` | Comment construire l'image |
| `k8s/` | Comment la faire tourner : 2 exemplaires, sans root, réseau fermé |
| `.github/workflows/deploy.yml` | Contrôles, image, publication |

Pour un autre langage, garder : le port 8080, une page `/healthz`, un processus sans root qui n'écrit pas sur le disque.

## Limites

- Aucune donnée n'est conservée : pas de base, pas de fichiers envoyés par les visiteurs.
- Le site ne peut appeler aucun autre serveur. Le navigateur du visiteur le peut, si la règle `Content-Security-Policy`
  de `app.py` l'autorise.
- Le dépôt et l'image sont publics : aucun secret dedans.
