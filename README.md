# gitops-etat

Page d'état de [plateforme-gitops](https://github.com/dimitricl/plateforme-gitops) : version publiée, date et résultat des
derniers contrôles de chaque projet. Créée depuis [gitops-modele](https://github.com/dimitricl/gitops-modele) et déployée
par la plateforme qu'elle décrit.

- Le navigateur du visiteur lit l'API publique de GitHub. Le site, lui, ne peut appeler aucun serveur, et ne contient aucun jeton.
- Un projet de plus : une ligne dans `PROJECTS`, en haut de `public/status.js`.
- GitHub limite chaque visiteur à 60 lectures par heure, soit 15 affichages.
