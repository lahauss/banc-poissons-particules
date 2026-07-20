# Simulation d'un banc de poissons par système de particules

Modélisation 3D du comportement collectif d'un banc de poissons, construite progressivement en 5 parties : du mouvement individuel aléatoire jusqu'à un réseau d'influence basé sur le champ de vision.

**Idée clé** : un comportement collectif complexe (cohésion, coordination, propagation d'information) émerge de règles locales simples — chaque poisson ne réagit qu'à son environnement proche, sans connaissance globale du banc ni leader permanent.

## Les 5 parties

1. **Mouvement aléatoire** — chaque poisson est une particule (position + vitesse) évoluant dans un cube avec rebond aux frontières. Valide la structure de base : classe Poisson, mise à jour, affichage 3D animé.
2. **Effet Trafalgar** — un leader change de comportement, et ce changement se propage de proche en proche (distance seuil) comme une onde à travers le banc.
3. **Règles d'Aoki** — trois forces locales combinées : répulsion (évite les collisions), alignement (direction commune), attraction (cohésion du groupe).
4. **Six voisins les plus proches** — passage d'une interaction métrique (rayon fixe) à une interaction topologique (nombre fixe de voisins), avec recherche efficace via cKDTree (scipy).
5. **Réseau d'influence visuelle** — chaque poisson ne réagit qu'aux poissons dans son cône de vision (produit scalaire). Le banc devient un graphe d'influence dynamique.

## Structure du projet

Chaque partie est autonome, avec son propre `main.py` (simulation + animation matplotlib) et `poisson.py` (classe Poisson).

## Installation

git clone <url-du-repo>
cd <nom-du-repo>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Testé avec Python 3.14.

## Exécution

Chaque partie se lance indépendamment et ouvre une fenêtre d'animation 3D :

cd partie1 && python3 main.py
cd partie3 && python3 main.py   # etc.

(le cd est nécessaire car main.py importe poisson.py situé dans le même dossier)

## Auteurs

Hiba HARAKA & Salma FADEL — ENSEEIHT (N7/INP Toulouse), 2A SN

## Limites et pistes d'amélioration

- Modèle simplifié : pas de physique de l'eau (courants, inertie réelle), poissons représentés par des flèches.
- Paramètres (rayons, coefficients de forces, angle de vision) choisis expérimentalement.
- Pistes : ajout d'un prédateur, d'obstacles, mesure quantitative de la cohésion (distance moyenne, composantes connexes du réseau d'influence).
