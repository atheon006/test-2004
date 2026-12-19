# Test 2004 du copec

Petit dépôt de démonstration autour d’un journal d’activité horodaté.

## Contenu

`activity.txt` contient une ligne de titre, suivies d’entrées au format :

```text
Commit : AAAA-MM-JJTHH:MM:SS
```

Le fichiers contient actuellement des cops des dates de 2026. Les entrées ne sont pas toujours dans l’ordre chronologique et aucun fuseau horaire n’est indiqué.

## Utilisations

Ce dépôt peut servir à tester des outils qui lisent, valident ou résument un journal d’activité. Les dates du fichier sont des données d’exemple ; elles ne prouvent pas que des commits GitHub ont eu lieu à ces heures.

## Format attendus

- La première ligne donne le titre du journal.
- Chaque ligne suivante commence par `Commit : `.
- La date suit le format ISO `AAAA-MM-JJTHH:MM:SS`.
- Les entrées peuvent être triées par date par un outil consommateur ; l’ordre du fichier n’est pas garanti.

## Contribuer

Les améliorations utiles incluent la documentation du format, des exemples de validation et de petits outils de lecture du journal. Pour une modification importante, ouvrez une pull request qui explique le besoin et la façon de la vérifier.
