"""
Tests avancés et expérimentations supplémentaires
pour le Mini-Projet 3: Diffusion distribuée
"""

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from broadcast_optimise import Reseau, StrategiesDiffusion, Simulateur


def test_differentes_densites():
    """Teste l'impact de la densité du réseau"""
    print("\n" + "="*70)
    print("TEST: IMPACT DE LA DENSITÉ DU RÉSEAU")
    print("="*70)
    
    densites = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
    n_noeuds = 30
    
    resultats = {
        'Flooding': [],
        'Spanning Tree': [],
        'Optimisé Topologie': []
    }
    
    for densite in densites:
        print(f"\nTest avec densité = {densite:.1f}")
        reseau = Reseau(n_noeuds, densite=densite, type_graphe='aleatoire')
        
        # Flooding
        res_flood = StrategiesDiffusion.flooding(reseau, 0)
        resultats['Flooding'].append(res_flood['messages'])
        
        # Spanning Tree
        res_tree = StrategiesDiffusion.spanning_tree(reseau, 0)
        resultats['Spanning Tree'].append(res_tree['messages'])
        
        # Optimisé
        res_opt = StrategiesDiffusion.optimise_topologie(reseau, 0)
        resultats['Optimisé Topologie'].append(res_opt['messages'])
    
    # Visualisation
    plt.figure(figsize=(10, 6))
    for strategie, msgs in resultats.items():
        plt.plot(densites, msgs, 'o-', label=strategie, linewidth=2, markersize=8)
    
    plt.xlabel('Densité du réseau', fontsize=12)
    plt.ylabel('Nombre de messages', fontsize=12)
    plt.title(f'Impact de la densité sur le nombre de messages (n={n_noeuds})', 
              fontsize=14)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('test_densite.png', dpi=150, bbox_inches='tight')
    print("\n✓ Graphique sauvegardé: test_densite.png")
    
    return resultats


def test_differentes_topologies():
    """Compare les performances selon différentes topologies"""
    print("\n" + "="*70)
    print("TEST: COMPARAISON DES TOPOLOGIES")
    print("="*70)
    
    n_noeuds = 30
    topologies = ['aleatoire', 'grille', 'petit_monde']
    
    resultats = {}
    
    for topo in topologies:
        print(f"\nTest sur topologie: {topo}")
        reseau = Reseau(n_noeuds, densite=0.3, type_graphe=topo)
        sim = Simulateur(reseau)
        sim.executer_toutes_strategies(source=0)
        resultats[topo] = sim.resultats
        
        # Afficher résumé
        print(f"  Flooding: {sim.resultats['Flooding']['messages']} messages")
        print(f"  Spanning Tree: {sim.resultats['Spanning Tree']['messages']} messages")
        print(f"  Optimisé: {sim.resultats['Optimisé Topologie']['messages']} messages")
    
    # Visualisation comparative
    fig, ax = plt.subplots(figsize=(12, 6))
    
    strategies = ['Flooding', 'Spanning Tree', 'Optimisé Topologie']
    x = np.arange(len(topologies))
    width = 0.25
    
    for i, strategie in enumerate(strategies):
        messages = [resultats[topo][strategie]['messages'] for topo in topologies]
        ax.bar(x + i*width, messages, width, label=strategie)
    
    ax.set_xlabel('Type de topologie', fontsize=12)
    ax.set_ylabel('Nombre de messages', fontsize=12)
    ax.set_title('Comparaison des stratégies selon la topologie', fontsize=14)
    ax.set_xticks(x + width)
    ax.set_xticklabels([t.capitalize() for t in topologies])
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('test_topologies.png', dpi=150, bbox_inches='tight')
    print("\n✓ Graphique sauvegardé: test_topologies.png")
    
    return resultats


def test_differentes_sources():
    """Teste l'impact du choix du nœud source"""
    print("\n" + "="*70)
    print("TEST: IMPACT DU NŒUD SOURCE")
    print("="*70)
    
    n_noeuds = 30
    reseau = Reseau(n_noeuds, densite=0.3, type_graphe='aleatoire')
    
    # Calculer la centralité pour choisir des sources représentatives
    centralite = nx.betweenness_centrality(reseau.graphe)
    noeuds_tries = sorted(centralite.items(), key=lambda x: x[1], reverse=True)
    
    # Sources: plus central, médian, périphérique
    source_centrale = noeuds_tries[0][0]
    source_mediane = noeuds_tries[len(noeuds_tries)//2][0]
    source_peripherique = noeuds_tries[-1][0]
    
    sources = {
        'Central': source_centrale,
        'Médian': source_mediane,
        'Périphérique': source_peripherique
    }
    
    resultats = {}
    
    for nom, source in sources.items():
        print(f"\nTest avec nœud source {nom} (ID={source})")
        sim = Simulateur(reseau)
        sim.executer_toutes_strategies(source=source)
        resultats[nom] = sim.resultats
        
        print(f"  Flooding: {sim.resultats['Flooding']['messages']} messages")
        print(f"  Optimisé: {sim.resultats['Optimisé Topologie']['messages']} messages")
    
    # Visualisation
    fig, ax = plt.subplots(figsize=(10, 6))
    
    strategies = ['Flooding', 'Optimisé Topologie']
    x = np.arange(len(sources))
    width = 0.35
    
    for i, strategie in enumerate(strategies):
        messages = [resultats[pos][strategie]['messages'] for pos in sources.keys()]
        ax.bar(x + i*width, messages, width, label=strategie)
    
    ax.set_xlabel('Position du nœud source', fontsize=12)
    ax.set_ylabel('Nombre de messages', fontsize=12)
    ax.set_title('Impact de la position du nœud source', fontsize=14)
    ax.set_xticks(x + width/2)
    ax.set_xticklabels(sources.keys())
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('test_sources.png', dpi=150, bbox_inches='tight')
    print("\n✓ Graphique sauvegardé: test_sources.png")
    
    return resultats


def analyse_statistique():
    """Analyse statistique sur plusieurs exécutions"""
    print("\n" + "="*70)
    print("ANALYSE STATISTIQUE (10 exécutions)")
    print("="*70)
    
    n_noeuds = 30
    n_exec = 10
    
    resultats = {
        'Flooding': [],
        'Spanning Tree': [],
        'Optimisé Topologie': []
    }
    
    for i in range(n_exec):
        print(f"\rExécution {i+1}/{n_exec}...", end='')
        reseau = Reseau(n_noeuds, densite=0.3, type_graphe='aleatoire')
        sim = Simulateur(reseau)
        sim.executer_toutes_strategies(source=0)
        
        for strategie in resultats.keys():
            resultats[strategie].append(sim.resultats[strategie]['messages'])
    
    print()
    
    # Calcul des statistiques
    print("\n" + "-"*70)
    print(f"{'Stratégie':<25} {'Moyenne':<12} {'Écart-type':<12} {'Min-Max'}")
    print("-"*70)
    
    for strategie, msgs in resultats.items():
        moyenne = np.mean(msgs)
        ecart_type = np.std(msgs)
        mini = np.min(msgs)
        maxi = np.max(msgs)
        
        print(f"{strategie:<25} {moyenne:<12.2f} {ecart_type:<12.2f} {mini}-{maxi}")
    
    # Box plot
    plt.figure(figsize=(10, 6))
    plt.boxplot(resultats.values(), labels=resultats.keys())
    plt.ylabel('Nombre de messages', fontsize=12)
    plt.title('Distribution du nombre de messages (10 exécutions)', fontsize=14)
    plt.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig('analyse_statistique.png', dpi=150, bbox_inches='tight')
    print("\n✓ Graphique sauvegardé: analyse_statistique.png")
    
    return resultats


def test_temps_execution():
    """Mesure précise des temps d'exécution"""
    print("\n" + "="*70)
    print("TEST: TEMPS D'EXÉCUTION DÉTAILLÉ")
    print("="*70)
    
    tailles = [10, 20, 30, 50, 75, 100]
    
    temps = {
        'Flooding': [],
        'Spanning Tree': [],
        'Optimisé Topologie': []
    }
    
    for n in tailles:
        print(f"\nTest avec {n} nœuds")
        reseau = Reseau(n, densite=0.3, type_graphe='aleatoire')
        sim = Simulateur(reseau)
        sim.executer_toutes_strategies(source=0)
        
        for strategie in temps.keys():
            temps[strategie].append(sim.resultats[strategie]['temps'] * 1000)  # en ms
            print(f"  {strategie}: {sim.resultats[strategie]['temps']*1000:.3f} ms")
    
    # Visualisation
    plt.figure(figsize=(10, 6))
    for strategie, t in temps.items():
        plt.plot(tailles, t, 'o-', label=strategie, linewidth=2, markersize=8)
    
    plt.xlabel('Nombre de nœuds', fontsize=12)
    plt.ylabel('Temps d\'exécution (ms)', fontsize=12)
    plt.title('Performance temporelle des stratégies', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('test_temps.png', dpi=150, bbox_inches='tight')
    print("\n✓ Graphique sauvegardé: test_temps.png")
    
    return temps


def rapport_complet():
    """Génère un rapport complet avec tous les tests"""
    print("\n" + "="*70)
    print("GÉNÉRATION DU RAPPORT COMPLET")
    print("="*70)
    
    # Exécuter tous les tests
    print("\n[1/5] Test de densité...")
    test_differentes_densites()
    
    print("\n[2/5] Test de topologies...")
    test_differentes_topologies()
    
    print("\n[3/5] Test de sources...")
    test_differentes_sources()
    
    print("\n[4/5] Analyse statistique...")
    analyse_statistique()
    
    print("\n[5/5] Test de temps d'exécution...")
    test_temps_execution()
    
    print("\n" + "="*70)
    print("TOUS LES TESTS TERMINÉS")
    print("="*70)
    print("\nFichiers générés:")
    print("  1. test_densite.png")
    print("  2. test_topologies.png")
    print("  3. test_sources.png")
    print("  4. analyse_statistique.png")
    print("  5. test_temps.png")
    print("\nCes graphiques peuvent être intégrés dans votre rapport.")


if __name__ == "__main__":
    # Menu interactif
    print("="*70)
    print("TESTS AVANCÉS - DIFFUSION DISTRIBUÉE")
    print("="*70)
    print("\nChoisissez une option:")
    print("  1. Test impact de la densité")
    print("  2. Test différentes topologies")
    print("  3. Test différentes sources")
    print("  4. Analyse statistique")
    print("  5. Test temps d'exécution")
    print("  6. Rapport complet (tous les tests)")
    print("  0. Quitter")
    
    choix = input("\nVotre choix (0-6): ")
    
    if choix == '1':
        test_differentes_densites()
    elif choix == '2':
        test_differentes_topologies()
    elif choix == '3':
        test_differentes_sources()
    elif choix == '4':
        analyse_statistique()
    elif choix == '5':
        test_temps_execution()
    elif choix == '6':
        rapport_complet()
    elif choix == '0':
        print("\nAu revoir!")
    else:
        print("\nChoix invalide!")
    
    if choix != '0':
        plt.show()
