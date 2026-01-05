# Mini-Projet 3: Diffusion Distribuée (Broadcast Optimisé)

**Module:** Advanced Algorithms and Complexity  
**Formation:** Master 1 Informatique Quantique  
**Université:** Sétif 1  
**Année:** 2025/2026

## 📋 Description

Ce projet implémente et compare trois stratégies de diffusion de messages dans un réseau distribué :

1. **Flooding** : Stratégie naïve où chaque nœud transmet le message à tous ses voisins
2. **Spanning Tree** : Diffusion via un arbre couvrant construit par BFS
3. **Optimisé selon la topologie** : Utilise la centralité des nœuds pour optimiser la diffusion

## 🎯 Objectifs

- Comprendre les algorithmes de diffusion distribuée
- Comparer l'efficacité de différentes stratégies en termes de nombre de messages
- Analyser l'impact de la topologie du réseau sur les performances
- Évaluer la scalabilité des algorithmes

## 🔧 Installation

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation des dépendances

```bash
pip install networkx matplotlib numpy
```

Ou utilisez le fichier requirements.txt :

```bash
pip install -r requirements.txt
```

## 🚀 Utilisation

### Exécution du programme principal

```bash
python broadcast_optimise.py
```

Le programme va :
1. Créer un réseau distribué de 30 nœuds
2. Exécuter les trois stratégies de diffusion
3. Afficher les résultats comparatifs dans la console
4. Générer trois graphiques :
   - `reseau.png` : Visualisation du réseau
   - `comparaison.png` : Comparaison du nombre de messages et temps d'exécution
   - `scalabilite.png` : Analyse de l'évolution avec la taille du réseau

### Personnalisation

Vous pouvez modifier les paramètres dans la fonction `main()` :

```python
N_NOEUDS = 30        # Nombre de nœuds dans le réseau
DENSITE = 0.3        # Densité des connexions (0-1)
SOURCE = 0           # Nœud source de la diffusion
```

Types de graphes disponibles :
- `'aleatoire'` : Graphe aléatoire d'Erdős-Rényi
- `'grille'` : Topologie en grille 2D
- `'petit_monde'` : Graphe de Watts-Strogatz

## 📊 Résultats Attendus

Le programme génère :

1. **Tableau comparatif** : Nombre de messages, nœuds atteints, temps d'exécution
2. **Analyse d'efficacité** : Overhead par rapport à l'optimum théorique
3. **Graphiques** : Visualisations comparatives et analyse de scalabilité

### Exemple de sortie

```
======================================================================
RÉSULTATS DE LA SIMULATION
======================================================================
Stratégie                 Messages        Nœuds      Temps (ms)
----------------------------------------------------------------------
Flooding                  156             30         2.345
Spanning Tree             29              30         1.234
Optimisé Topologie        29              30         1.567
======================================================================
```

## 🏗️ Structure du Code

### Classes principales

- **`Reseau`** : Représentation du réseau sous forme de graphe
  - Création de différents types de topologies
  - Visualisation du réseau
  
- **`StrategiesDiffusion`** : Implémentation des algorithmes
  - `flooding()` : Stratégie naïve
  - `spanning_tree()` : Arbre couvrant
  - `optimise_topologie()` : Version optimisée
  
- **`Simulateur`** : Exécution et comparaison des stratégies
  - Collecte des métriques
  - Génération de rapports
  - Visualisation des résultats

### Fonctions auxiliaires

- `experimentation_taille_reseau()` : Teste différentes tailles de réseau
- `main()` : Point d'entrée du programme

## 📈 Métriques Évaluées

1. **Nombre de messages** : Coût en communication
2. **Temps d'exécution** : Performance computationnelle
3. **Efficacité** : Comparaison avec l'optimum théorique (n-1)
4. **Overhead** : Surplus de messages par rapport à l'optimum
5. **Scalabilité** : Évolution avec la taille du réseau

## 🔬 Expérimentations

Le programme inclut une expérimentation automatique testant :
- Réseaux de 10, 20, 30, 50, 100 nœuds
- Comparaison avec l'optimum théorique
- Analyse de la scalabilité de chaque stratégie

## 📝 Analyse Théorique

### Complexités

- **Flooding** : O(|E|) messages dans le pire cas (|E| = nombre d'arêtes)
- **Spanning Tree** : O(|V|-1) messages optimum (|V| = nombre de nœuds)
- **Optimisé** : O(|V|-1) messages avec meilleure latence

### Propriétés

- Tous les algorithmes garantissent la **couverture complète** du réseau
- Le Spanning Tree et l'algorithme optimisé atteignent l'**optimum en nombre de messages**
- L'algorithme optimisé réduit la **latence** en priorisant les nœuds centraux

## 🐛 Dépannage

### Le graphique ne s'affiche pas
```bash
# Installez le backend approprié
pip install PyQt5
# ou
pip install tkinter
```

### Erreur d'import networkx
```bash
pip install --upgrade networkx
```

## 📚 Références

- Tanenbaum & Van Steen, *Distributed Systems*
- Lynch, *Distributed Algorithms*
- NetworkX Documentation: https://networkx.org/

## 👤 Auteur

Allag Amir taqiyeddine
Bendib Mohamed Nadhir
Cheniti Moussa

Master 1 Informatique Quantique  
Université Sétif 1  

## 📄 Licence

Ce projet est réalisé dans le cadre du module Advanced Algorithms and Complexity.

## 📧 Contact

Pour toute question, veuillez contacter : [amirallag2@gmail.com]

---

**Date de soumission:** 5 janvier 2026  
**Responsable du module:** Dr Hadi F
