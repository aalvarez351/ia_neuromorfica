# Guía de Ejecución del Proyecto IA Neuromórfica Democratizada

## Requisitos Previos
- **Python 3.8+** instalado
- **Node.js 16+** instalado
- **Git** para control de versiones

## Instalación y Configuración

### 1. Clonar/Preparar el Proyecto
```bash
# Si no está clonado
git clone <url-del-repo>
cd ia_neuromorfica
```

### 2. Configurar Backend Python
```bash
# Crear entorno virtual
python setup_env.py

# O manualmente
python -m venv venv
venv\Scripts\activate  # Windows
# pip install -r requirements.txt
```

### 3. Configurar Frontend Vue.js (Mantis)
```bash
# Instalar dependencias
npm install

# Verificar instalación
npm list
```

## Ejecución del Proyecto

### Opción 1: Desarrollo Completo (Recomendado)
```bash
# Terminal 1: Backend
venv\Scripts\activate
python web/app.py
# Servidor en http://localhost:8000
```

```bash
# Terminal 2: Frontend
npm run dev
# Servidor en http://localhost:3000
```

### Opción 2: Solo Backend (HTML Simple)
```bash
venv\Scripts\activate
python web/app.py
# Abrir http://localhost:8000 en navegador
```

### Opción 3: Producción
```bash
# Build frontend
npm run build

# Servir con backend
venv\Scripts\activate
python web/app.py
# Frontend integrado en http://localhost:8000
```

## Cómo Ver el Proyecto

### Interfaz Principal
- **URL:** http://localhost:3000 (desarrollo) o http://localhost:8000 (producción)
- **Dashboard:** Vista general con métricas y gráficos
- **Experimentos:** Ejecutar MLP baseline y SNN híbrido
- **Resultados:** Ver precisión, tiempos, energía en bloques informativos
- **Gráficos:** Comparaciones visuales de rendimiento

### Navegación
- **Header:** Navegación a Paper Científico y Código
- **Sidebar:** Menús para diferentes secciones
- **Idioma:** Selector English/Español

### Funcionalidades Clave
1. **Ejecutar Experimentos:**
   - Clic en "Ejecutar Baseline MLP" o "Ejecutar SNN + MLP"
   - Ver resultados en tiempo real

2. **Ver Gráficos:**
   - Gráficos de precisión y tiempo en el dashboard
   - Imágenes de plots generadas automáticamente

3. **Explorar Contenido:**
   - Paper científico completo
   - Documentación técnica del código
   - Explicaciones detalladas de cada componente

## Troubleshooting

### Error: ModuleNotFoundError
```bash
# Asegurar venv activado
venv\Scripts\activate
pip install -r requirements.txt
```

### Error: Puerto 8000 ocupado
```bash
# Matar proceso
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Error: npm install falla
```bash
# Limpiar cache
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Error: "vite" no se reconoce
```bash
# Instalar dependencias primero
npm install

# Si aún falla, instalar Vite globalmente
npm install -g vite

# Reiniciar terminal/PowerShell
# O usar npx
npx vite

# Verificar instalación
npm list vite
```

### Plots no aparecen
```bash
# Generar manualmente
python experiments/scripts/benchmark.py
# Reiniciar servidor
```

## Verificación
- **Backend:** http://localhost:8000/docs (API docs)
- **Frontend:** http://localhost:3000 (interfaz React)
- **Experimentos:** Deben mostrar resultados en ~30 segundos
- **Gráficos:** Aparecen en /plots/ después de ejecución

¡El proyecto está listo para explorar la IA neuromórfica de manera interactiva!