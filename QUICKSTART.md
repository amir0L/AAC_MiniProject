# 🚀 Guide de Démarrage Rapide

## Installation en 3 étapes

### 1. Cloner le dépôt
```bash
git clone [VOTRE_URL_GITHUB]
cd mini-projet-diffusion-distribuee
```

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Exécuter le programme
```bash
python broadcast_optimise.py
```

---

## 📁 Fichiers du Projet

```
mini-projet-diffusion-distribuee/
│
├── broadcast_optimise.py       # Programme principal ⭐
├── tests_avances.py            # Tests supplémentaires
├── requirements.txt            # Dépendances Python
├── README.md                   # Documentation complète
├── QUICKSTART.md              # Ce fichier
│
└── resultats/                 # Dossier généré automatiquement
    ├── reseau.png
    ├── comparaison.png
    ├── scalabilite.png
    └── [autres graphiques...]
```

---

## ⚡ Exécution Rapide

### Programme principal
```bash
python broadcast_optimise.py
```

**Sortie attendue:**
- Tableau comparatif dans le terminal
- 3 graphiques PNG générés automatiquement

**Durée:** ~5-10 secondes

---

### Tests avancés
```bash
python tests_avances.py
```

**Menu interactif:**
```
1. Test impact de la densité
2. Test différentes topologies
3. Test différentes sources
4. Analyse statistique
5. Test temps d'exécution
6. Rapport complet (tous les tests)
0. Quitter
```

---

## 🎯 Utilisation Basique

### Exemple 1 : Réseau simple
```python
from broadcast_optimise import Reseau, Simulateur

# Créer un réseau de 20 nœuds
reseau = Reseau(n_noeuds=20, densite=0.3)

# Simuler les stratégies
sim = Simulateur(reseau)
sim.executer_toutes_strategies(source=0)

# Afficher les résultats
sim.afficher_resultats()
```

### Exemple 2 : Personnalisation
```python
# Réseau en grille
reseau_grille = Reseau(25, densite=0.3, type_graphe='grille')

# Réseau petit monde
reseau_pm = Reseau(30, densite=0.3, type_graphe='petit_monde')

# Visualiser
reseau_grille.visualiser("Ma Grille")
```

### Exemple 3 : Tests multiples
```python
from tests_avances import test_differentes_densites

# Tester plusieurs densités
resultats = test_differentes_densites()
```

---

## 📊 Résultats Générés

### Graphiques du programme principal
| Fichier | Description |
|---------|-------------|
| `reseau.png` | Visualisation du réseau |
| `comparaison.png` | Comparaison messages et temps |
| `scalabilite.png` | Évolution avec la taille |

### Graphiques des tests avancés
| Fichier | Description |
|---------|-------------|
| `test_densite.png` | Impact de la densité |
| `test_topologies.png` | Comparaison topologies |
| `test_sources.png` | Impact du nœud source |
| `analyse_statistique.png` | Distribution statistique |
| `test_temps.png` | Performance temporelle |

---

## 🔧 Configuration Rapide

### Modifier le nombre de nœuds
Dans `broadcast_optimise.py`, ligne ~350 :
```python
N_NOEUDS = 30  # Changez cette valeur
```

### Modifier la densité
```python
DENSITE = 0.3  # Valeur entre 0 et 1
```

### Changer le nœud source
```python
SOURCE = 0  # ID du nœud (0 à N_NOEUDS-1)
```

---

## ❓ FAQ Rapide

### Le programme ne démarre pas
```bash
# Vérifier Python
python --version  # Doit être >= 3.8

# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### Les graphiques ne s'affichent pas
```bash
# Installer un backend graphique
pip install PyQt5
# OU
sudo apt-get install python3-tk
```

### Erreur "module not found"
```bash
# Vérifier l'installation
pip list | grep networkx
pip list | grep matplotlib

# Réinstaller si nécessaire
pip install networkx matplotlib numpy
```

---

## 🎓 Pour le Rapport

### Graphiques à inclure
1. **Section Résultats** :
   - `comparaison.png`
   - `scalabilite.png`

2. **Section Analyse** :
   - `test_topologies.png`
   - `analyse_statistique.png`

3. **Section Modélisation** :
   - `reseau.png`

### Tableaux à générer
Copiez la sortie console du programme pour créer vos tableaux.

---

## 📝 Checklist Soumission

- [ ] Code testé et fonctionnel
- [ ] Tous les graphiques générés
- [ ] README.md à jour avec lien GitHub
- [ ] Rapport rédigé (8-12 pages)
- [ ] Rapport exporté en PDF
- [ ] Lien GitHub ajouté dans le rapport
- [ ] Dépôt sur Moodle avant le **5 janvier 2026 23h59**

---

## 💡 Astuces

### Régénérer tous les graphiques
```bash
# Programme principal
python broadcast_optimise.py

# Tests complets
python tests_avances.py
# Puis choisir option 6
```

### Tester rapidement
```bash
# Réseau petit pour test rapide
# Modifier N_NOEUDS = 10 dans le code
python broadcast_optimise.py
```

### Sauvegarder les résultats
```bash
# Créer un dossier
mkdir resultats

# Déplacer les images
mv *.png resultats/
```

---

## 📧 Support

Pour toute question :
1. Consultez d'abord le `README.md` complet
2. Vérifiez les erreurs communes ci-dessus
3. Contactez : [votre.email@univ-setif.dz]

---

## ✅ Validation Rapide

Après installation, testez avec :
```bash
python -c "from broadcast_optimise import Reseau; r = Reseau(10); print('✓ Installation OK')"
```

Si vous voyez `✓ Installation OK`, tout est prêt !

---

**Bon courage pour votre projet ! 🎯**

*Dernière mise à jour : 5 janvier 2026*