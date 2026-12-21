<div align="center">

# System Diagnostics

**Application CLI en Python pour l'inspection système, l'orchestration de diagnostics et l'exportation de rapports JSON.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Type](https://img.shields.io/badge/Type-CLI%20Tool-0f172a?style=for-the-badge)
![Output](https://img.shields.io/badge/Output-JSON-065f46?style=for-the-badge)
![Architecture](https://img.shields.io/badge/Architecture-Modulaire-0369a1?style=for-the-badge)

[Présentation](#-1-présentation) · [Architecture](#-3-architecture-du-projet) · [Installation](#-4-installation) · [Utilisation](#-6-commandes-de-diagnostic) · [Tests](#-8-tests-manuels)

</div>

---

# System Diagnostics

## 1. Présentation

**System Diagnostics** est une application CLI développée en Python permettant d'effectuer différents diagnostics sur un système informatique.

L'application permet notamment de :

- Inspecter les informations de l'environnement d'exécution.
- Analyser un répertoire et son système de fichiers.
- Examiner les processus en cours d'exécution.
- Exécuter certaines commandes système autorisées.
- Effectuer un diagnostic complet.
- Exporter les résultats sous forme de rapports JSON.
- Enregistrer les événements et les erreurs dans des fichiers de logs.

## 2. Technologies utilisées

| Technologie | Utilité |
|---|---|
| Python | Langage principal |
| argparse | Gestion des arguments CLI |
| pathlib | Gestion des chemins et fichiers |
| os | Interaction avec le système |
| subprocess | Exécution des commandes système |
| logging | Journalisation |
| json | Exportation des résultats |
| python-dotenv | Chargement des variables d'environnement |
| psutil | Inspection des processus et informations système |

## 3. Architecture du projet

```text
system_diagnostics/
│
├── main.py
├── config.py
├── exceptions.py
├── logging_config.py
│
├── core/
│   ├── __init__.py
│   ├── system_inspector.py
│   └── diagnostics_manager.py
│
├── services/
│   ├── __init__.py
│   ├── environment_service.py
│   ├── filesystem_service.py
│   ├── process_service.py
│   └── command_service.py
│
├── exporters/
│   ├── __init__.py
│   └── json_exporter.py
│
├── cli/
│   ├── __init__.py
│   └── argument_parser.py
│
├── data/
├── reports/
├── logs/
└── temp/
```

### Responsabilités des principaux modules

- `main.py` : point d'entrée de l'application et gestion globale des erreurs.
- `config.py` : chargement et validation de la configuration.
- `exceptions.py` : définition des exceptions personnalisées.
- `logging_config.py` : configuration du système de logging.
- `core/` : logique principale et orchestration des diagnostics.
- `services/` : opérations d'inspection du système.
- `exporters/` : exportation des résultats.
- `cli/` : gestion des arguments et options de la ligne de commande.
- `reports/` : stockage des rapports générés.
- `logs/` : stockage des fichiers de journalisation.
- `temp/` : fichiers temporaires.

## 4. Installation

### Prérequis

- Python 3.10 ou version ultérieure.
- pip.
- Git (facultatif).

### Cloner le projet

```bash
git clone <URL_DU_DEPOT>
cd <DOSSIER_DU_PROJET>
```

### Créer un environnement virtuel

Windows :

```powershell
python -m venv .venv
```

Activer l'environnement :

```powershell
.venv\Scripts\Activate.ps1
```

Linux :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

### Configuration

Créer ou vérifier le fichier `.env` à partir du modèle `.env.example` (ou `.env.exemple`, selon le nom présent dans le dépôt).

Renseigner les variables de configuration nécessaires avant de lancer l'application.

## 5. Exécution de l'application

**Important :** exécuter les commandes depuis le répertoire parent du package `system_diagnostics`.

Lancer l'application avec le module Python :

```bash
python -m system_diagnostics.main
```

Afficher l'aide :

```bash
python -m system_diagnostics.main --help
```

## 6. Commandes de diagnostic

### Diagnostic de l'environnement

```bash
python -m system_diagnostics.main --environment
```

Permet d'inspecter les informations relatives à l'environnement d'exécution.

### Diagnostic du système de fichiers

```bash
python -m system_diagnostics.main --filesystem
```

Inspecte le répertoire configuré ou le répertoire indiqué avec `--directory`.

Exemple :

```bash
python -m system_diagnostics.main --filesystem --directory .
```

### Diagnostic des processus

```bash
python -m system_diagnostics.main --processes
```

Permet d'obtenir des informations sur les processus en cours d'exécution.

### Diagnostic complet

```bash
python -m system_diagnostics.main --full-diagnostic
```

Exécute l'ensemble des diagnostics disponibles et rassemble les résultats.

## 7. Exportation JSON

L'application prend en charge l'exportation des résultats au format JSON.

Exemple :

```bash
python -m system_diagnostics.main --environment --export json --report reports/environment_report.json
```

Pour un diagnostic complet :

```bash
python -m system_diagnostics.main --full-diagnostic --export json --report reports/full_report.json
```

Les rapports sont enregistrés dans le répertoire indiqué par `--report`, selon les validations et règles définies par l'application.

## 8. Tests manuels

Les commandes suivantes permettent de vérifier le fonctionnement de l'application.

### Test 1 : Afficher l'aide

```powershell
python -m system_diagnostics.main --help
```

Résultat attendu : affichage de l'aide et des options disponibles.

### Test 2 : Diagnostic de l'environnement

```powershell
python -m system_diagnostics.main --environment
echo $LASTEXITCODE
```

Résultat attendu :

```text
Code de sortie : 0
```

### Test 3 : Argument obligatoire absent

```powershell
python -m system_diagnostics.main
echo $LASTEXITCODE
```

Résultat attendu : affichage d'un message d'erreur `argparse` indiquant qu'un diagnostic est obligatoire.

```text
Code de sortie : 2
```

### Test 4 : Diagnostic complet

```powershell
python -m system_diagnostics.main --full-diagnostic
echo $LASTEXITCODE
```

Résultat attendu : exécution des différents diagnostics et génération des résultats.

### Test 5 : Interruption avec Ctrl+C

Lancer un diagnostic :

```powershell
python -m system_diagnostics.main --full-diagnostic
```

Pendant son exécution, appuyer sur `Ctrl+C`.

Résultat attendu :

```text
Arrêt propre du programme.
Code de sortie : 130
```

### Test 6 : Erreur applicative

Provoquer volontairement une erreur contrôlée, par exemple une erreur d'exportation avec une destination invalide, conformément aux validations du projet.

Vérifier :

- L'affichage d'un message d'erreur.
- L'enregistrement de l'erreur dans les logs.
- Le code de sortie `1`.

### Vérifier les codes de sortie

| Code | Signification |
|---|---|
| `0` | Exécution réussie |
| `1` | Erreur applicative ou inattendue |
| `2` | Erreur d'utilisation de la CLI |
| `130` | Interruption utilisateur avec Ctrl+C |

## 9. Logging

L'application utilise le module standard `logging` de Python.

Les logs permettent de suivre :

- Le démarrage et la fin de l'application.
- L'exécution des diagnostics.
- Les opérations réalisées par les services.
- Les erreurs et exceptions rencontrées.

Les fichiers de logs sont stockés dans le répertoire `logs/`.

La configuration utilise notamment :

- Des niveaux de journalisation différents.
- Un formatter personnalisé.
- Un handler console.
- Un `RotatingFileHandler` pour la gestion des fichiers de logs.

## 10. Gestion des exceptions

L'application utilise une hiérarchie d'exceptions personnalisées.

```text
Exception
└── ApplicationError
    ├── ConfigurationError
    │   ├── MissingConfigError
    │   └── InvalidConfigError
    ├── DirectoryError
    ├── InspectionError
    ├── ProcessError
    ├── CommandExecutionError
    └── ExportError
```

La gestion globale des erreurs est centralisée dans `main.py`.

## 11. Fonctionnalités principales

- [x] Architecture modulaire.
- [x] Environnement virtuel.
- [x] Configuration avec `.env`.
- [x] Gestion des exceptions personnalisées.
- [x] Logging centralisé.
- [x] Inspection de l'environnement.
- [x] Inspection du système de fichiers.
- [x] Inspection des processus.
- [x] Exécution contrôlée de commandes système.
- [x] Orchestration des diagnostics avec la POO.
- [x] Exportation JSON.
- [x] Interface CLI avec argparse.
- [x] Gestion globale des erreurs.
- [x] Tests fonctionnels manuels.

## 12. Améliorations futures

- Ajouter des tests automatisés avec `pytest`.
- Améliorer la couverture des tests.
- Ajouter de nouveaux types de diagnostics.
- Développer des formats d'exportation supplémentaires.
- Améliorer les validations des arguments CLI.
- Ajouter des fonctionnalités de surveillance système.

## 13. Objectif pédagogique

Ce projet a été réalisé dans le cadre d'un parcours d'apprentissage Python afin de mettre en pratique plusieurs notions :

- Programmation procédurale et orientée objet.
- Architecture et modularité.
- Gestion des fichiers et du système.
- Gestion des erreurs.
- Journalisation professionnelle.
- Automatisation avec Python.
- Création d'interfaces en ligne de commande.
- Exportation et structuration des données.

---

**Project:** System Diagnostics  
**Language:** Python  
**Type:** CLI System Inspection Tool  
**Output format:** JSON
