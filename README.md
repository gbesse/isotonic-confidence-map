# isotonic-confidence-map

## Français

Calibrer une confiance monotone en séparant calibration et évaluation.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m isotonic_confidence_map examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Ajuste une calibration isotone pondérée PAV sur le jeu de calibration seul, après regroupement des scores égaux. Rend la fonction en escalier et le Brier avant/après sur des IDs d’évaluation distincts, même quand il empire.

### Limites

Algorithme classique, interpolation en escalier explicitement choisie ; aucune garantie hors distribution ni amélioration systématique. IDs distincts ne prouvent pas indépendance statistique.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Calibrate monotone confidence with separate calibration and evaluation.

Synthetic data; no network access or secret required.

```sh
python -m isotonic_confidence_map examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Fits weighted PAV isotonic calibration on calibration data only, after grouping equal scores. Reports the step mapping and before/after Brier on distinct evaluation IDs, including deterioration.

### Limits

Classical algorithm with explicitly chosen step interpolation; no out-of-distribution guarantee or systematic improvement. Distinct IDs do not prove statistical independence.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Calibrar confianza monótona separando calibración y evaluación.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m isotonic_confidence_map examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Ajusta calibración isotónica PAV ponderada solo con calibración, agrupando puntuaciones iguales. Informa función escalonada y Brier antes/después en IDs distintos, incluso si empeora.

### Límites

Algoritmo clásico con interpolación escalonada explícita; sin garantía fuera de distribución o mejora sistemática. IDs distintos no prueban independencia estadística.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.isotonic_regression.html


## Mise à jour / Update / Actualización

Le rapport compte les scores de validation strictement hors de la plage de calibration où les prédictions sont ramenées aux bornes.

Count evaluation scores outside the calibration range. The existing endpoint clamping policy is preserved.

Contar puntuaciones de evaluación fuera del rango de calibración. Se conserva la política de limitar a los extremos.
