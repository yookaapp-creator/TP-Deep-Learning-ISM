
# TP Deep Learning — ISM Dakar

Travaux pratiques réalisés dans le cadre du **Master 2 Big Data & Data Stratégie** à l'ISM Dakar.

**Étudiant :** Younes Atoui  
**Technologies :** Python, TensorFlow, Keras, NumPy, Pandas, Matplotlib et Scikit-learn.

## Exercice 2 — Classification de voitures et d'avions

Objectif : construire des modèles capables de distinguer automatiquement les voitures et les avions à partir d'images.

### Travaux réalisés

- Préparation des images et Data Augmentation.
- Construction et entraînement d'un CNN classique.
- Transfer Learning avec VGG16 pré-entraîné sur ImageNet.
- Évaluation et comparaison des modèles.
- Sauvegarde et tests sur de nouvelles images.

### Résultats

| Modèle | Accuracy sur le test |
|---|---:|
| CNN classique | 90 % |
| VGG16 | 100 % |

Évaluation réalisée sur 100 images de test.

## Exercice 3 — Prédiction du rendement du riz

Objectif : prédire le rendement du riz en kilogrammes à partir de caractéristiques agricoles et météorologiques.

### Travaux réalisés

- Exploration et nettoyage des données.
- Encodage des variables catégorielles.
- Standardisation des données.
- Construction et entraînement d'un réseau MLP.
- Évaluation avec MAE, RMSE et R².
- Sauvegarde et rechargement du modèle.
- Simulations sur les engrais, la pluviométrie et les parcelles agricoles.

### Résultats

| Métrique | Résultat |
|---|---:|
| MAE | 723,12 kg |
| RMSE | 984,42 kg |
| R² | 0,9887 |

Évaluation réalisée sur 468 observations de test.

## Organisation du projet

- `exercice_2_voitures_avions/` : classification d'images avec CNN et VGG16.
- `exercice_3_rendement_riz/` : prédiction du rendement du riz avec MLP.

Les résultats présentés correspondent aux jeux de test utilisés pendant les travaux pratiques et ne garantissent pas des performances identiques sur de nouvelles données.

## Auteur

**Younes Atoui**  
Master 2 Big Data & Data Stratégie — ISM Dakar
