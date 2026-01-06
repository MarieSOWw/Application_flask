# Application-Flask-Dashboard
Application Flask-Dash qui met en évidence l 'Analyse de données complète de la production d'énergie solaire  et d'assurance avec des KPIs et visualisations interactives.
# 📊 Application Flask + Dash - Analyse de Données

Application web d'analyse de données avec deux dashboards interactifs :
- **Dashboard Assurance** : Analyse complète des données d'assurance
- **Dashboard Énergie Solaire** : Monitoring de la production solaire

## 🏗️ Architecture du Projet

```
APPLICATION_FLASK/
│
├── app.py                          # Configuration Flask principale
├── run.py                          # Point d'entrée de l'application
├── requirements.txt                # Dépendances Python
├── README.md                       # Documentation
│
├── templates/                      # Templates HTML
│   └── base.html                   # Page d'accueil
│
├── dashboards/                     # Dashboards Dash
│   ├── __init__.py                 # Initialisation du package
│   ├── dash1.py                    # Dashboard Assurance
│   └── dash2.py                    # Dashboard Énergie Solaire
│
└── data/                           # Données CSV
    ├── assurance_data_1000.csv     # Données d'assurance
    └── salar_data.csv              # Données solaires

```

## 🚀 Installation

### 1. Cloner ou télécharger le projet

```bash
cd APPLICATION_FLASK
```

### 2. Créer un environnement virtuel (recommandé)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

## ▶️ Lancement de l'Application

```bash
python run.py
```

L'application sera accessible sur : **http://127.0.0.1:5000/**

## 📱 Navigation

- **Page d'accueil** : http://127.0.0.1:5000/
- **Dashboard Assurance** : http://127.0.0.1:5000/dash1/
- **Dashboard Énergie Solaire** : http://127.0.0.1:5000/dash2/

## 📊 Dashboard Assurance (dash1)

### KPIs Principaux
- Total des assurés
- Prime moyenne
- Total des sinistres
- Montant total des sinistres
- Âge moyen des assurés

### Graphiques avec Interprétations
1. **Répartition par Type d'Assurance** (Pie Chart)
   - Visualise la distribution des types d'assurance
   - *Interprétation* : Identifie le type dominant et les préférences clients

2. **Analyse par Région** (Barres groupées)
   - Compare les primes et sinistres par région
   - *Interprétation* : Identifie les zones à fort potentiel et à risque

3. **Distribution par Âge** (Histogramme)
   - Montre la répartition démographique
   - *Interprétation* : Aide à adapter les offres selon les profils d'âge

4. **Analyse des Sinistres** (Subplots)
   - Nombre et montant moyen des sinistres par type
   - *Interprétation* : Évalue le risque par catégorie d'assurance

5. **Bonus/Malus** (Box Plot)
   - Distribution des coefficients par type
   - *Interprétation* : Identifie les profils à bonus/malus

6. **Prime vs Sinistres** (Scatter)
   - Relation entre prime et montant des sinistres
   - *Interprétation* : Optimise la tarification

### Filtres Dynamiques
- Type d'assurance
- Région
- Sexe

## ☀️ Dashboard Énergie Solaire (dash2)

### KPIs Principaux
- DC Power total
- AC Power total
- Irradiation moyenne
- Température module moyenne
- Total Yield
- Efficacité de conversion

### Graphiques avec Interprétations
1. **Évolution DC/AC Power** (Ligne temporelle)
   - Production dans le temps
   - *Interprétation* : Tendances et pertes de conversion

2. **Irradiation par Mois** (Barres)
   - Moyenne mensuelle
   - *Interprétation* : Saisonnalité de la production

3. **Températures** (Lignes)
   - Ambiante vs Module
   - *Interprétation* : Impact sur l'efficacité

4. **DC vs AC** (Scatter)
   - Relation et taux de conversion
   - *Interprétation* : Performance de l'onduleur

5. **Rendement Quotidien** (Area)
   - Daily Yield dans le temps
   - *Interprétation* : Production journalière

6. **Pattern Horaire** (Barres + Ligne)
   - Production et irradiation par heure
   - *Interprétation* : Heures de pic

7. **Corrélation** (Heatmap)
   - Relations entre variables
   - *Interprétation* : Dépendances clés

### Filtres Dynamiques
- Mois
- Plage horaire

## 🎨 Fonctionnalités

✅ **Design Moderne et Responsive**
- Interface époustouflante avec animations
- Compatible mobile, tablette et desktop
- Palette de couleurs professionnelle

✅ **Interactivité Avancée**
- Filtres en temps réel
- Graphiques Plotly interactifs
- Hover tooltips détaillés

✅ **Interprétations Automatiques**
- Chaque graphique accompagné d'une analyse
- Insights basés sur les données filtrées
- KPIs contextuels

✅ **Performance Optimisée**
- Chargement rapide
- Mise à jour dynamique
- Callbacks efficaces

## 🛠️ Technologies Utilisées

- **Flask 3.0.0** : Framework web Python
- **Dash 2.14.2** : Dashboards interactifs
- **Plotly 5.18.0** : Visualisations
- **Pandas 2.1.4** : Manipulation de données
- **Bootstrap/Font Awesome** : UI/Icons

## 📦 Structure des Données

### assurance_data_1000.csv
- `id_assure` : ID unique
- `age` : Âge de l'assuré
- `sexe` : Masculin/Féminin
- `type_assurance` : Auto, Habitation, Vie, Santé
- `duree_contrat` : Durée en années
- `montant_prime` : Prime en FCFA
- `nb_sinistres` : Nombre de sinistres
- `montant_sinistres` : Montant en FCFA
- `date_derniere_sinistre` : Date
- `region` : Dakar, Thiès, etc.
- `bonus_malus` : Coefficient

### salar_data.csv
- `DateTime` : Date et heure
- `DC_Power` : Puissance DC (kW)
- `AC_Power` : Puissance AC (kW)
- `Ambient_Temperature` : Température ambiante (°C)
- `Module_Temperature` : Température module (°C)
- `Irradiation` : Irradiation solaire
- `Daily_Yield` : Rendement quotidien (kWh)
- `Total_Yield` : Rendement total (kWh)

## 🐛 Dépannage

### Erreur "Module not found"
```bash
pip install -r requirements.txt
```

### Port déjà utilisé
Modifiez le port dans `run.py` :
```python
app.run(debug=True, port=5001)
```

### Données CSV non trouvées
Vérifiez que les fichiers CSV sont dans le dossier `data/`

## 📈 Améliorations Futures

- [ ] Export des graphiques en PDF
- [ ] Authentification utilisateur
- [ ] Base de données (PostgreSQL/MySQL)
- [ ] API REST
- [ ] Dashboard temps réel (WebSocket)
- [ ] Machine Learning (prédictions)

##  Auteur

Développé par Marie Sow

## 📄 Licence

MIT License - Libre d'utilisation

---

**Note** : Pour toute question ou suggestion, n'hésitez pas à contribuer !
