Ce projet a pour objectif de collecter des données de football à l’aide du web scraping (Selenium), puis de les transformer et nettoyer afin d’assurer leur qualité. Les données seront ensuite modélisées et stockées dans une base de données PostgreSQL. Enfin, un modèle de machine learning sera entraîné pour prédire l’équipe gagnante d’un match.




Ce projet a pour objectif de collecter des données de football à l’aide du web scraping (Selenium), puis de les transformer et nettoyer afin d’assurer leur qualité. Les données seront ensuite modélisées et stockées dans une base de données PostgreSQL. Enfin, un modèle de machine learning sera entraîné pour prédire l’équipe gagnante d’un match.
Référentiels
Compétences transversales
[2023] Certification RNCP Développeur.se en intelligence artificielle
Contexte du projet
Ce projet innovant vise à développer une solution complète d’analyse prédictive pour le football professionnel. En exploitant les données massives disponibles, l’objectif est de construire un écosystème data-driven capable d’anticiper les résultats des matchs et d’optimiser les stratégies sportives des équipes.

Notre approche repose sur un pipeline de données intégré composé de plusieurs étapes :

Web Scraping

Collecter les données de football à partir du site FBref à l’aide de Selenium.
Extraire les informations sur les équipes participant à la Premier League pour la saison 2024–2025.
Pour chaque équipe, récupérer :
Les informations détaillées sur les joueurs (nom, poste, nationalité, etc.)
Les matchs joués durant la saison, avec leurs statistiques clés.
Organiser les données collectées et les exporter au format CSV pour les étapes suivantes.
Transformation des données

Nettoyage : suppression ou traitement des valeurs manquantes et incohérentes.
Standardisation : harmonisation des unités, formats de date et noms de colonnes pour garantir la cohérence et la qualité des données.
Stockage et modélisation

Les données transformées sont ensuite stockées dans une base de données relationnelle (PostgreSQL), selon un modèle conceptuel et logique structuré.

Le modèle comprend les tables suivantes :

competition(idcompetition, nomcompetition);
saison(id_saison, annee);
equipe(idequipe, nomequipe, idcompetition, idsaison);
joueur(idjoueur, nomjoueur, position, nationalite, id_equipe);
resultatmatch(idresultat, idmatch, idequipe, butsmarques, butsconcedes, resultat ENUM('Victoire', 'Défaite', 'Nul'));
statistiquejoueur(idstats, idjoueur, buts, passesdecisives, nbmatchesplayed, cartonsjaunes, cartonsrouges);
Concevoir un diagramme UML pour modéliser la structure et les relations de la base de données.

Analyse des données


L’analyse des données repose sur l’exécution de requêtes SQL permettant d’extraire des informations clés sur les performances des joueurs et des équipes.

Les principales analyses prévues sont les suivantes :

Top 10 des meilleurs buteurs — Identifier les joueurs ayant marqué le plus de buts.
Joueurs les plus décisifs — Calculer le total buts + passes décisives pour repérer les joueurs les plus influents.
Joueurs les plus disciplinés — Analyser les statistiques de cartons jaunes et rouges.
Répartition des nationalités des joueurs par équipe.
Nombre total de buts par équipe — Évaluer la puissance offensive de chaque équipe.
Moyenne de buts marqués et encaissés par match — Mesurer l’efficacité et la défense moyenne des équipes.
Classement des équipes — Établir un classement basé sur les résultats (victoire = 3 pts, nul = 1 pt).
Équipes avec la meilleure défense (par buts concédés) :
Meilleurs buteurs par équipe — Identifier le meilleur buteur dans chaque formation.
Nombre total de matchs joués par équipe — Comptabiliser les participations de chaque équipe au cours de la saison.
Implémenter le Dashboard avec Streamlit:

Configurer la connexion à la base de données avec SQLAlchemy.
Récupérer les données nécessaires via des requêtes SQL
Intégrer les données dans des visualisations interactives avec Streamlit : Créez des fonctions Python pour chaque graphique.
Affichez les graphiques dynamiquement en fonction des filtres sélectionnés par l’utilisateur.
Ajouter un tableau interactif (avec st.dataframe) pour afficher les données filtrées.
Intégrer un bouton pour permettre aux utilisateurs de télécharger les données filtrées au format CSV.
Modalités pédagogiques
Travail individuel

Temporalité : 5 jours

Période : Du 27/10/2025 au 31/10/2025 à 17h30