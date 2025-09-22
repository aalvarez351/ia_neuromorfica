# Índice de Archivos del Proyecto IA Neuromórfica Democratizada

## Estructura General
El proyecto sigue una arquitectura modular en 4 capas (Infraestructura, Software, Orquestación, Acceso), implementada en una estructura de directorios clara.

## Archivos en Carpeta Base
### Documentación Principal
- **architecture.md**: Arquitectura IT en 4 capas con diagramas Mermaid.
- **project_structure.md**: Estructura de directorios detallada.
- **scientific_paper.md**: Paper científico doctoral con ecuaciones y referencias IEEE.
- **professional_version.md**: Resumen ejecutivo profesional.
- **simple_explanation.md**: Explicación accesible para principiantes.
- **visibility_structure.md**: Diseño de UI/UX para dashboards.
- **professional_web_structure.md**: Estructura web Mantis-inspired para entornos profesionales.
- **data_management_plan.md**: Gestión de datasets y experimentos.
- **deployment_plan.md**: Estrategias de despliegue y democratización.
- **final_steps.md**: Guía de implementación final.
- **hardware_requirements.md**: Requisitos de hardware local/cloud.
- **software_requirements.md**: Dependencias Python y simuladores.
- **initial_configs.md**: Configuraciones iniciales documentadas.

### Configuración
- **config/hardware_config.json**: Especificaciones de hardware actual.
- **config/simulator_config.py**: Parámetros SNN (T, tau, etc.).
- **config/experiment_config.yaml**: Configuración de experimentos MNIST.

### Código Fuente (src/)
- **src/__init__.py**: Paquete Python.
- **src/simulators/custom_encoders.py**: Implementación LIF y rate-to-spike.
- **src/models/mlp_baseline.py**: Modelo MLP Scikit-learn.
- **src/models/snn_mlp_hybrid.py**: Híbrido SNN + MLP.
- **src/utils/data_loader.py**: Carga y preprocesamiento MNIST.
- **src/utils/visualization.py**: Gráficos matplotlib y Chart.js.
- **src/utils/metrics.py**: Cálculo de precisión, tiempo, energía.
- **src/utils/energy_monitor.py**: Monitoreo de recursos.

### Experimentos
- **experiments/scripts/run_baseline.py**: Ejecución MLP.
- **experiments/scripts/run_snn_simulation.py**: Ejecución SNN híbrido.
- **experiments/scripts/benchmark.py**: Comparativa completa.

### Aplicación Web
- **web/app.py**: Backend FastAPI con endpoints.
- **web/templates/index.html**: Página principal con 6 bloques informativos.
- **web/templates/paper.html**: Paper científico web.
- **web/templates/code.html**: Página de código y explicaciones.

### Infraestructura
- **docker/Dockerfile**: Contenedor para despliegue.
- **requirements.txt**: Dependencias Python.
- **setup_env.py**: Script de instalación de venv.
- **.gitignore**: Exclusiones Git.
- **README.md**: Descripción general del proyecto.

## Actualización según Estructura Web Profesional
Siguiendo el diseño Mantis-inspired:
- **Header Profesional**: Logo, navegación breadcrumb, selector idioma.
- **Sidebar**: Dashboard, experimentos, visualizaciones, docs, API.
- **Contenido Principal**: Panel de control con widgets KPI, gráficos interactivos.
- **Footer**: Copyright, enlaces repositorios, colaboradores.

### Tecnologías Recomendadas
- Frontend: React/TypeScript con Material-UI.
- Backend: FastAPI con PostgreSQL.
- Seguridad: OAuth2, rate limiting.
- Monitoreo: ELK Stack.

Todos los archivos están documentados y listos para contribución open-source.