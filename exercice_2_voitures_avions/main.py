# ==========================================================
# TP DEEP LEARNING - CLASSIFICATION VOITURES ET AVIONS
# Étudiant : Younes Atoui
# Classe : Master 2 Big Data & Data Stratégie - ISM Dakar
# ==========================================================

# ÉTAPE 1 : IMPORTATION DES BIBLIOTHÈQUES

# TensorFlow : permet de construire et d'entraîner
# des modèles de Deep Learning.
import tensorflow as tf

# Sequential : permet de construire un réseau de neurones
# en empilant les couches les unes après les autres.
from tensorflow.keras.models import Sequential

# Ces couches serviront à construire notre CNN.
from tensorflow.keras.layers import (
    Input,
    Conv2D,
    MaxPooling2D,
    Flatten,
    Dense,
    Dropout
)

# ImageDataGenerator : permet de charger et de transformer
# les images pendant l'entraînement.
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Matplotlib : permet d'afficher des graphiques
# pour analyser les performances du modèle.
import matplotlib.pyplot as plt

# Path : facilite la gestion des chemins des dossiers.
from pathlib import Path

print("Toutes les bibliothèques ont été importées avec succès !")




# ==========================================================
# ÉTAPE 2 : VÉRIFICATION DES DONNÉES
# ==========================================================

# __file__ représente le chemin de notre fichier main.py.
# .parent permet de récupérer le dossier qui contient main.py.
dossier_projet = Path(__file__).resolve().parent

# Définir les chemins vers les images
dossier_train = dossier_projet / "data_cnn" / "train"
dossier_test = dossier_projet / "data_cnn" / "test"

# Vérifier que les dossiers existent
print("\nVÉRIFICATION DES DOSSIERS")
print("Dossier entraînement :", dossier_train.exists())
print("Dossier test :", dossier_test.exists())

# Compter les images JPG de chaque catégorie
train_cars = len(list((dossier_train / "cars").glob("*.jpg")))
train_planes = len(list((dossier_train / "planes").glob("*.jpg")))

test_cars = len(list((dossier_test / "cars").glob("*.jpg")))
test_planes = len(list((dossier_test / "planes").glob("*.jpg")))

# Afficher les résultats
print("\nNOMBRE D'IMAGES")
print("Voitures entraînement :", train_cars)
print("Avions entraînement :", train_planes)
print("Voitures test :", test_cars)
print("Avions test :", test_planes)