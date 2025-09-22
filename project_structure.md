# Estructura Final del Proyecto IA Neuromórfica Democratizada

Estructura consolidada sin redundancias, enfocada en funcionalidad y mantenibilidad.

```
ia_neuromorfica/
├── README.md                       # Punto de entrada principal
├── scientific_paper.md             # Paper científico doctoral
├── simple_explanation.md           # Explicación accesible
├── architecture.md                 # Arquitectura técnica completa
├── project_structure.md            # Esta documentación
├── execution_guide.md              # Guía de instalación/ejecución
├── requirements.txt                # Dependencias Python
├── setup_env.py                    # Setup automatizado
├── .gitignore                      # Control de versiones
├── config/                         # Configuraciones
│   ├── hardware_config.json
│   ├── simulator_config.py
│   └── experiment_config.yaml
├── src/                            # Código fuente Python
│   ├── __init__.py
│   ├── simulators/custom_encoders.py
│   ├── models/
│   │   ├── mlp_baseline.py
│   │   └── snn_mlp_hybrid.py
│   └── utils/
│       ├── data_loader.py
│       ├── visualization.py
│       ├── metrics.py
│       └── energy_monitor.py
├── experiments/                    # Experimentos
│   ├── scripts/
│   │   ├── run_baseline.py
│   │   ├── run_snn_simulation.py
│   │   └── benchmark.py
│   └── results/                    # Resultados generados
│       ├── logs/
│       ├── plots/
│       └── reports/
├── web/                            # Backend FastAPI
│   ├── app.py
│   ├── static/
│   └── templates/
├── public/                         # Frontend Vue.js (Mantis)
├── docker/                         # Contenerización
│   └── Dockerfile
└── .github/                        # CI/CD (si aplica)
```

## Principios de Diseño
- **Sin Redundancias:** Información consolidada en archivos específicos
- **Separación de Concerns:** Backend/Frontend claramente delimitados
- **Documentación Jerárquica:** README → Guías específicas → Detalles técnicos
- **Mantenibilidad:** Estructura modular y bien documentada

## Archivos Clave
- **README.md:** Inicio rápido y overview
- **scientific_paper.md:** Contribución académica
- **architecture.md:** Diseño técnico completo
- **execution_guide.md:** Setup y troubleshooting
- **project_structure.md:** Mapa del proyecto

Esta estructura optimizada facilita la contribución, mantenimiento y escalabilidad del proyecto.