# Model benchmark 

## ehrshot

- Web: https://som-shahlab.github.io/ehrshot-website/
- Code: https://github.com/som-shahlab/ehrshot-benchmark/
- Model: https://huggingface.co/StanfordShahLab/clmbr-t-base
- Data: https://stanford.redivis.com/datasets/53gc-8rhx41kgt

## Hospital clinic

- Data: https://physionet.org/content/barcelona-ward-deterioration/1.0/
- Code: https://github.com/xborrat/Clinical_Deterioration_models

## genphenia

- Web: https://genphenia.com/
- Code: https://github.com/dimi-lab/PPAR/
- Code: https://github.com/gianluccacolangelo/GraPhens
- Paper: https://www.biorxiv.org/content/10.64898/2026.03.19.712946v1.full.pdf
- 
## Training

- https://bygsystems.net/mrcrsc-lms/course/view.php?id=95
- https://www.citiprogram.org/

## Estructura del proyecto

```
├── configs/          # Configuración de experimentos
├── data/             # Datos (ignorados por git)
│   ├── raw/          # Originales, sin modificar
│   ├── interim/      # Transformaciones intermedias
│   └── processed/    # Listos para entrenar
├── models/           # Modelos entrenados (ignorados por git)
├── notebooks/        # Análisis exploratorio
├── reports/figures/  # Resultados y gráficas
├── src/
│   ├── data/         # Carga y limpieza
│   ├── features/     # Construcción de variables
│   ├── models/       # Entrenamiento y predicción
│   └── evaluation/   # Métricas y comparación
└── tests/
```
