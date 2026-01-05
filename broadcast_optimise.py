"""
Mini-Projet 3: Diffusion distribuée (Broadcast optimisé)
Master 1 Informatique Quantique - AAC
Auteur: [Votre nom]
Date: Janvier 2026

Ce programme compare trois stratégies de diffusion dans un réseau distribué:
1. Flooding (simple mais coûteux)
2. Spanning Tree (arbre couvrant)
3. Optimisé selon la topologie
"""

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from collections import deque
import time


class Reseau:
    """Classe représentant un réseau distribué sous forme de graphe"""
    
    def __init__(self, n_noeuds, densite=0.3, type_graphe='aleatoire'):
        """
        Initialise un réseau
        
        Args:
            n_noeuds: nombre de nœuds dans le réseau
            densite: densité des connexions (0-1)
            type_graphe: 'aleatoire', 'grille', 'petit_monde'
        """
        self.n_noeuds = n_noeuds
        self.graphe = self._creer_graphe(n_noeuds, densite, type_graphe)
        self.messages_envoyes = 0
        
    def _creer_graphe(self, n, densite, type_graphe):
        """Crée différents types de graphes"""
        if type_graphe == 'aleatoire':
            # Graphe aléatoire d'Erdős-Rényi
            G = nx.erdos_renyi_graph(n, densite)
            # S'assurer que le graphe est connexe
            while not nx.is_connected(G):
                G = nx.erdos_renyi_graph(n, densite)
        elif type_graphe == 'grille':
            # Grille 2D
            k = int(np.sqrt(n))
            G = nx.grid_2d_graph(k, k)
            # Convertir les labels de tuples en entiers
            mapping = {node: i for i, node in enumerate(G.nodes())}
            G = nx.relabel_nodes(G, mapping)
        elif type_graphe == 'petit_monde':
            # Graphe de Watts-Strogatz (petit monde)
            k = max(4, int(n * densite))
            G = nx.watts_strogatz_graph(n, k, 0.3)
        else:
            raise ValueError(f"Type de graphe inconnu: {type_graphe}")
        
        return G
    
    def visualiser(self, titre="Réseau", noeuds_actifs=None):
        """Visualise le graphe"""
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(self.graphe, seed=42)
        
        # Colorer les nœuds actifs différemment
        if noeuds_actifs:
            couleurs = ['red' if n in noeuds_actifs else 'lightblue' 
                       for n in self.graphe.nodes()]
        else:
            couleurs = 'lightblue'
        
        nx.draw(self.graphe, pos, 
                node_color=couleurs,
                node_size=500,
                with_labels=True,
                font_size=10,
                font_weight='bold',
                edge_color='gray',
                width=2)
        
        plt.title(titre)
        plt.axis('off')
        plt.tight_layout()
        return plt
    
    def reinitialiser_compteur(self):
        """Réinitialise le compteur de messages"""
        self.messages_envoyes = 0


class StrategiesDiffusion:
    """Implémentation des différentes stratégies de diffusion"""
    
    @staticmethod
    def flooding(reseau, source):
        """
        Stratégie 1: Flooding naïf
        Chaque nœud transmet le message à tous ses voisins
        """
        reseau.reinitialiser_compteur()
        visites = set([source])
        file = deque([source])
        messages = 0
        arbre_diffusion = []
        
        while file:
            noeud_actuel = file.popleft()
            
            # Envoyer à tous les voisins
            for voisin in reseau.graphe.neighbors(noeud_actuel):
                messages += 1
                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)
                    arbre_diffusion.append((noeud_actuel, voisin))
        
        reseau.messages_envoyes = messages
        return {
            'visites': visites,
            'messages': messages,
            'arbre': arbre_diffusion
        }
    
    @staticmethod
    def spanning_tree(reseau, source):
        """
        Stratégie 2: Diffusion via arbre couvrant (BFS)
        Construction d'un arbre couvrant puis diffusion sur cet arbre
        """
        reseau.reinitialiser_compteur()
        
        # Phase 1: Construction de l'arbre couvrant (BFS)
        visites = set([source])
        file = deque([source])
        arbre = []
        
        while file:
            noeud_actuel = file.popleft()
            
            for voisin in reseau.graphe.neighbors(noeud_actuel):
                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)
                    arbre.append((noeud_actuel, voisin))
        
        # Phase 2: Diffusion sur l'arbre (nombre de messages = nombre d'arêtes)
        messages = len(arbre)
        reseau.messages_envoyes = messages
        
        return {
            'visites': visites,
            'messages': messages,
            'arbre': arbre
        }
    
    @staticmethod
    def optimise_topologie(reseau, source):
        """
        Stratégie 3: Optimisé selon la topologie
        Utilise les propriétés du graphe pour minimiser les messages
        - Identifie les nœuds à forte centralité pour diffusion prioritaire
        - Évite les redondances en exploitant la structure
        """
        reseau.reinitialiser_compteur()
        
        # Calcul de la centralité des nœuds
        centralite = nx.betweenness_centrality(reseau.graphe)
        
        visites = set([source])
        file = deque([source])
        arbre = []
        messages = 0
        
        while file:
            noeud_actuel = file.popleft()
            
            # Trier les voisins par centralité (décroissante)
            voisins_non_visites = [v for v in reseau.graphe.neighbors(noeud_actuel) 
                                   if v not in visites]
            voisins_tries = sorted(voisins_non_visites, 
                                  key=lambda x: centralite[x], 
                                  reverse=True)
            
            for voisin in voisins_tries:
                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)
                    arbre.append((noeud_actuel, voisin))
                    messages += 1
        
        reseau.messages_envoyes = messages
        
        return {
            'visites': visites,
            'messages': messages,
            'arbre': arbre
        }


class Simulateur:
    """Classe pour simuler et comparer les stratégies"""
    
    def __init__(self, reseau):
        self.reseau = reseau
        self.resultats = {}
    
    def executer_toutes_strategies(self, source=0):
        """Execute toutes les stratégies et collecte les résultats"""
        strategies = {
            'Flooding': StrategiesDiffusion.flooding,
            'Spanning Tree': StrategiesDiffusion.spanning_tree,
            'Optimisé Topologie': StrategiesDiffusion.optimise_topologie
        }
        
        for nom, strategie in strategies.items():
            debut = time.time()
            resultat = strategie(self.reseau, source)
            duree = time.time() - debut
            
            self.resultats[nom] = {
                'messages': resultat['messages'],
                'noeuds_atteints': len(resultat['visites']),
                'temps': duree,
                'arbre': resultat['arbre']
            }
        
        return self.resultats
    
    def afficher_resultats(self):
        """Affiche un tableau comparatif des résultats"""
        print("\n" + "="*70)
        print("RÉSULTATS DE LA SIMULATION")
        print("="*70)
        print(f"{'Stratégie':<25} {'Messages':<15} {'Nœuds':<10} {'Temps (ms)'}")
        print("-"*70)
        
        for nom, res in self.resultats.items():
            print(f"{nom:<25} {res['messages']:<15} "
                  f"{res['noeuds_atteints']:<10} {res['temps']*1000:.3f}")
        
        print("="*70)
    
    def comparer_graphiquement(self):
        """Génère des graphiques comparatifs"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        strategies = list(self.resultats.keys())
        messages = [self.resultats[s]['messages'] for s in strategies]
        temps = [self.resultats[s]['temps']*1000 for s in strategies]
        
        # Graphique 1: Nombre de messages
        axes[0].bar(strategies, messages, color=['red', 'green', 'blue'])
        axes[0].set_ylabel('Nombre de messages')
        axes[0].set_title('Coût en Messages par Stratégie')
        axes[0].tick_params(axis='x', rotation=15)
        
        # Graphique 2: Temps d'exécution
        axes[1].bar(strategies, temps, color=['red', 'green', 'blue'])
        axes[1].set_ylabel('Temps (ms)')
        axes[1].set_title('Temps d\'Exécution par Stratégie')
        axes[1].tick_params(axis='x', rotation=15)
        
        plt.tight_layout()
        return plt
    
    def analyser_efficacite(self):
        """Calcule des métriques d'efficacité"""
        print("\n" + "="*70)
        print("ANALYSE D'EFFICACITÉ")
        print("="*70)
        
        # Messages optimum théorique (n-1 pour arbre couvrant)
        opt_theorique = self.reseau.n_noeuds - 1
        
        for nom, res in self.resultats.items():
            overhead = ((res['messages'] - opt_theorique) / opt_theorique) * 100
            print(f"\n{nom}:")
            print(f"  - Messages envoyés: {res['messages']}")
            print(f"  - Optimum théorique: {opt_theorique}")
            print(f"  - Overhead: {overhead:.1f}%")
            print(f"  - Efficacité: {(opt_theorique/res['messages'])*100:.1f}%")


def experimentation_taille_reseau():
    """Expérimente avec différentes tailles de réseau"""
    tailles = [10, 20, 30, 50, 100]
    resultats_flood = []
    resultats_tree = []
    resultats_opt = []
    
    print("\n" + "="*70)
    print("EXPÉRIMENTATION: IMPACT DE LA TAILLE DU RÉSEAU")
    print("="*70)
    
    for n in tailles:
        print(f"\nTesting réseau avec {n} nœuds...")
        reseau = Reseau(n, densite=0.3, type_graphe='aleatoire')
        sim = Simulateur(reseau)
        sim.executer_toutes_strategies(source=0)
        
        resultats_flood.append(sim.resultats['Flooding']['messages'])
        resultats_tree.append(sim.resultats['Spanning Tree']['messages'])
        resultats_opt.append(sim.resultats['Optimisé Topologie']['messages'])
    
    # Visualisation
    plt.figure(figsize=(10, 6))
    plt.plot(tailles, resultats_flood, 'o-', label='Flooding', linewidth=2)
    plt.plot(tailles, resultats_tree, 's-', label='Spanning Tree', linewidth=2)
    plt.plot(tailles, resultats_opt, '^-', label='Optimisé', linewidth=2)
    plt.plot(tailles, [n-1 for n in tailles], '--', label='Optimum théorique', 
             color='gray', linewidth=2)
    
    plt.xlabel('Nombre de nœuds')
    plt.ylabel('Nombre de messages')
    plt.title('Scalabilité des Stratégies de Diffusion')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    return plt


def main():
    """Fonction principale"""
    print("="*70)
    print("MINI-PROJET 3: DIFFUSION DISTRIBUÉE (BROADCAST OPTIMISÉ)")
    print("Master 1 Informatique Quantique - AAC")
    print("="*70)
    
    # Configuration
    N_NOEUDS = 30
    DENSITE = 0.3
    SOURCE = 0
    
    # Créer le réseau
    print(f"\nCréation d'un réseau avec {N_NOEUDS} nœuds...")
    reseau = Reseau(N_NOEUDS, densite=DENSITE, type_graphe='aleatoire')
    
    # Visualiser le réseau
    print("Visualisation du réseau...")
    plt_reseau = reseau.visualiser("Réseau Distribué")
    plt_reseau.savefig('reseau.png', dpi=150, bbox_inches='tight')
    print("✓ Graphique sauvegardé: reseau.png")
    
    # Simuler les stratégies
    print(f"\nExécution des stratégies depuis le nœud {SOURCE}...")
    simulateur = Simulateur(reseau)
    simulateur.executer_toutes_strategies(source=SOURCE)
    
    # Afficher les résultats
    simulateur.afficher_resultats()
    simulateur.analyser_efficacite()
    
    # Comparaison graphique
    print("\nGénération des graphiques comparatifs...")
    plt_comp = simulateur.comparer_graphiquement()
    plt_comp.savefig('comparaison.png', dpi=150, bbox_inches='tight')
    print("✓ Graphique sauvegardé: comparaison.png")
    
    # Expérimentation avec différentes tailles
    print("\n\nLancement de l'expérimentation de scalabilité...")
    plt_scale = experimentation_taille_reseau()
    plt_scale.savefig('scalabilite.png', dpi=150, bbox_inches='tight')
    print("✓ Graphique sauvegardé: scalabilite.png")
    
    print("\n" + "="*70)
    print("SIMULATION TERMINÉE")
    print("="*70)
    print("\nFichiers générés:")
    print("  - reseau.png: Visualisation du réseau")
    print("  - comparaison.png: Comparaison des stratégies")
    print("  - scalabilite.png: Analyse de scalabilité")
    print("\nMerci d'avoir utilisé ce programme!")


if __name__ == "__main__":
    main()
    plt.show()
