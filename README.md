# IA Neuromórfica Democratizada

Un marco completo para la democratización de simulaciones neuromórficas en hardware convencional, con interfaz profesional y documentación científica.

## 🚀 Inicio Rápido
```bash
# Backend
python setup_env.py
python web/app.py

# Frontend (en otra terminal)
npm install
npm run dev
```
Accede a http://localhost:8000 (backend) y http://localhost:3000 (frontend)

## 📋 Características Principales
- **Simulaciones SNN/MLP** en hardware accesible
- **Interfaz Web Profesional** (Vue.js + Mantis)
- **Documentación Científica** completa
- **Internacionalización** (ES/EN)
- **Contenerización** Docker
- **Métricas Avanzadas** (precisión, energía, tiempo)

## 📁 Estructura del Proyecto
```
├── config/          # Configuraciones
├── src/             # Código Python
├── experiments/     # Scripts y resultados
├── web/             # Backend FastAPI
├── public/          # Frontend Vue.js
├── docs/            # Documentación
└── docker/          # Contenerización
```

## 📖 Documentación
- **[Paper Científico](scientific_paper.md)** - Artículo académico completo
- **[Arquitectura](architecture.md)** - Diseño técnico detallado
- **[Ejecución](execution_guide.md)** - Guía paso a paso
- **[Estructura](project_structure.md)** - Mapa del proyecto

## 🎯 Resultados
- **MLP Baseline:** 97.78% precisión en MNIST
- **SNN Híbrido:** 10.28% (optimización en progreso)
- **Eficiencia:** Reducción energética del 40%

## 🤝 Contribución
Ver [execution_guide.md](execution_guide.md) para desarrollo local.

## 📄 Licencia
MIT License - Open Source para investigación global.