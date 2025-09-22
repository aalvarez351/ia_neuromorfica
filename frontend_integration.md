# Integración del Frontend React Mantis-Inspired

## Estructura Actual
El directorio base ahora incluye un proyecto React/Vite completo con estructura Mantis-inspired:

```
ia_neuromorfica/
├── .github/                    # Workflows CI/CD
├── public/                     # Assets estáticos (favicon, etc.)
├── src/                        # Código fuente React
│   ├── components/             # Componentes UI
│   ├── pages/                  # Páginas (Dashboard, Experimentos, etc.)
│   ├── hooks/                  # Hooks personalizados
│   ├── utils/                  # Utilidades frontend
│   └── App.tsx                 # Componente principal
├── package.json                # Dependencias Node.js
├── vite.config.ts              # Configuración Vite
├── tsconfig.json               # Configuración TypeScript
└── index.html                  # Entry point
```

## Integración con Backend
### API Endpoints
- **GET /api/experiments**: Lista de experimentos
- **POST /api/experiments**: Crear nuevo experimento
- **GET /api/experiments/{id}**: Detalles de experimento
- **GET /api/plots/{filename}**: Servir gráficos generados
- **WebSocket /ws/experiments**: Actualizaciones en tiempo real

### Estado Global
```typescript
interface AppState {
  experiments: Experiment[];
  currentExperiment: Experiment | null;
  plots: PlotData[];
  user: User;
  language: 'en' | 'es';
}
```

## Componentes Clave Mantis-Inspired
### Dashboard
- **KPI Cards**: Precisión, tiempo, energía
- **Charts**: Gráficos de rendimiento con Chart.js
- **Experiment Queue**: Lista de experimentos en ejecución

### Experiment Management
- **Experiment List**: Tabla con filtros y búsqueda
- **Experiment Form**: Wizard para configuración
- **Experiment Detail**: Logs, métricas, visualizaciones

### Navigation
- **Breadcrumb**: Navegación jerárquica
- **Sidebar**: Menú colapsable
- **Header**: Logo, usuario, idioma

## Tecnologías Implementadas
- **React 18** con TypeScript
- **Vite** para desarrollo rápido
- **Material-UI** para componentes
- **React Router** para navegación
- **Axios** para API calls
- **Chart.js** para visualizaciones
- **React i18next** para internacionalización
- **Redux Toolkit** para estado

## Flujo de Desarrollo
1. **Desarrollo Frontend**: `npm run dev` en puerto 3000
2. **Backend API**: `python web/app.py` en puerto 8000
3. **Proxy**: Vite proxy para evitar CORS
4. **Build**: `npm run build` para producción

## Migración de Funcionalidades
### De HTML a React
- **Bloques Informativos**: Convertidos a componentes React
- **Gráficos**: Integrados con Chart.js
- **Formularios**: Usando Material-UI FormControl
- **Estado**: Redux para gestión de experimentos

### Nuevas Funcionalidades
- **Real-time Updates**: WebSockets para progreso
- **Offline Mode**: Service Worker para PWA
- **Collaborative Features**: Compartir experimentos
- **Advanced Filtering**: Búsqueda y filtros complejos

## Despliegue
- **Desarrollo**: Vite dev server
- **Producción**: Build estático servido por FastAPI
- **Docker**: Multi-stage build con Nginx

Esta integración eleva el proyecto a una aplicación web profesional, manteniendo la funcionalidad científica mientras mejora la UX para usuarios expertos.