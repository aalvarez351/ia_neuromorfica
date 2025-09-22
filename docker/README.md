# 🐳 IA Neuromórfica Democratizada - Docker

Esta guía explica cómo ejecutar la plataforma completa de IA Neuromórfica Democratizada usando Docker y Docker Compose.

## 📋 Prerrequisitos

- **Docker** (versión 20.10 o superior)
- **Docker Compose** (versión 2.0 o superior)
- **Git** (para clonar el repositorio)
- Mínimo **4GB RAM** disponible
- Mínimo **2GB espacio en disco**

### Verificar instalación:
```bash
docker --version
docker-compose --version
# o en versiones nuevas de Docker:
docker compose version
```

## 🚀 Inicio Rápido

### Opción 1: Script automático (Recomendado)
```bash
# Clonar el repositorio
git clone <repository-url>
cd ia_neuromorfica

# Ejecutar script de inicio
./docker/start.sh
```

### Opción 2: Manual
```bash
# Construir e iniciar todos los servicios
docker-compose up --build -d

# O con Docker Compose v2
docker compose up --build -d
```

## 📱 Acceder a la Aplicación

Una vez iniciados los contenedores:

- 🌐 **Aplicación principal:** http://localhost
- 🔧 **API Backend:** http://localhost/api/
- 📚 **Documentación API:** http://localhost/api/docs
- 🩺 **Health Check:** http://localhost/health

## 🏗️ Arquitectura de Contenedores

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   nginx         │    │   frontend      │    │   backend       │
│   (puerto 80)   │◄──►│   Vue.js        │    │   Python        │
│                 │    │   (puerto 80)   │    │   (puerto 8001) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                        │                     │
         └────────────────────────┼─────────────────────┘
                                  ▼
                         ┌─────────────────┐
                         │   redis         │
                         │   (puerto 6379) │
                         └─────────────────┘
```

### Servicios:

1. **nginx**: Reverse proxy que combina frontend y backend
2. **frontend**: Aplicación Vue.js compilada para producción
3. **backend**: API FastAPI con modelos de IA neuromórfica
4. **redis**: Cache opcional para mejorar rendimiento

## 📊 Funcionalidades Disponibles

### ✅ Completamente Funcional:
- 🧠 **Visualización neuromórfica** en tiempo real
- 🧪 **Ejecución de experimentos** científicos
- 📈 **Análisis de resultados** con gráficos
- 🏠 **Análisis inmobiliario** con datos reales panameños
- 📚 **Documentación completa** y guías de uso
- 🌐 **Interfaz multi-idioma** (Español/Inglés)

### 🎯 Casos de Uso:
- **Educación:** Aprender IA neuromórfica interactivamente
- **Investigación:** Ejecutar experimentos reproducibles
- **Negocios:** Análisis de datos inmobiliarios
- **Desarrollo:** Probar algoritmos de IA avanzada

## 🛠️ Comandos Útiles

### Gestión de contenedores:
```bash
# Ver estado de contenedores
docker-compose ps

# Ver logs en tiempo real
docker-compose logs -f

# Ver logs de un servicio específico
docker-compose logs -f backend

# Reiniciar un servicio
docker-compose restart backend

# Acceder a un contenedor
docker-compose exec backend bash
```

### Desarrollo y debugging:
```bash
# Reconstruir sin cache
docker-compose build --no-cache

# Ejecutar solo backend para desarrollo
docker-compose up backend

# Limpiar contenedores detenidos
docker-compose down --remove-orphans
docker system prune -f
```

### Backup y restauración:
```bash
# Backup de datos
docker run --rm -v ia_neuromorfica_redis_data:/data -v $(pwd):/backup alpine tar czf /backup/redis_backup.tar.gz -C /data .

# Backup de resultados
docker-compose exec backend tar czf /app/results_backup.tar.gz experiments/results/
docker cp neuromorphic_backend:/app/results_backup.tar.gz ./
```

## 🔧 Configuración Avanzada

### Variables de entorno:
```yaml
# En docker-compose.yml, sección backend
environment:
  - PYTHONPATH=/app
  - LOG_LEVEL=INFO
  - MAX_WORKERS=4
  - REDIS_URL=redis://redis:6379
```

### Escalado de servicios:
```bash
# Escalar backend para más capacidad
docker-compose up -d --scale backend=3
```

### Configuración SSL (Opcional):
```bash
# Generar certificados auto-firmados
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout docker/ssl/key.pem -out docker/ssl/cert.pem

# Habilitar SSL en nginx.conf (descomentar sección server 443)
```

## 📈 Monitoreo y Métricas

### Health checks:
```bash
# Verificar salud de todos los servicios
curl http://localhost/health

# Verificar API backend
curl http://localhost/api/docs

# Verificar frontend
curl -I http://localhost
```

### Rendimiento:
```bash
# Uso de recursos
docker stats

# Logs de rendimiento
docker-compose logs | grep -i "performance\|time\|memory"
```

## 🐛 Troubleshooting

### Problemas comunes:

**❌ "Port already in use"**
```bash
# Liberar puertos
docker-compose down
# O cambiar puertos en docker-compose.yml
```

**❌ "No space left on device"**
```bash
# Limpiar Docker
docker system prune -a --volumes -f
```

**❌ "Backend unhealthy"**
```bash
# Verificar logs del backend
docker-compose logs backend
# Reiniciar backend
docker-compose restart backend
```

**❌ "Frontend not loading"**
```bash
# Reconstruir frontend
docker-compose build --no-cache frontend
docker-compose up -d frontend
```

## 🔄 Actualización

```bash
# Detener servicios
./docker/stop.sh

# Actualizar código
git pull origin main

# Reconstruir e iniciar
./docker/start.sh
```

## 📚 Documentación Adicional

- 📖 **Guía de Uso:** http://localhost/user-guide
- 🔬 **Documentación Técnica:** Ver archivos `.md` en raíz
- 🛠️ **API Reference:** http://localhost/api/docs
- 🧠 **Sobre IA Neuromórfica:** Ver sección de investigación

## 🤝 Contribuir

Para contribuir al proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature
3. Desarrolla usando los contenedores Docker
4. Prueba con `docker-compose up --build`
5. Envía un Pull Request

## 📞 Soporte

- 📧 **Email:** neuromorphic.ai@protonmail.com
- 💰 **Donaciones BTC:** bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5
- 🐛 **Issues:** GitHub Issues del repositorio

---

**¡La IA Neuromórfica Democratizada ahora está completamente containerizada y lista para revolucionar el acceso a la inteligencia artificial avanzada!** 🚀