#!/bin/bash

# Script de verificación de salud para IA Neuromórfica Democratizada
# Uso: ./docker/healthcheck.sh

echo "🏥 Verificando salud de IA Neuromórfica Democratizada"
echo "==================================================="

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Función para verificar servicio
check_service() {
    local service=$1
    local url=$2
    local name=$3

    echo -n "🔍 Verificando $name ($url)... "

    if curl -s --max-time 10 "$url" > /dev/null 2>&1; then
        echo -e "${GREEN}✅ OK${NC}"
        return 0
    else
        echo -e "${RED}❌ FALLANDO${NC}"
        return 1
    fi
}

# Verificar si Docker está ejecutándose
if ! docker info > /dev/null 2>&1; then
    echo -e "${RED}❌ Error: Docker no está ejecutándose${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Docker está ejecutándose${NC}"

# Verificar contenedores
echo ""
echo "🐳 Verificando contenedores Docker..."
if command -v docker-compose &> /dev/null; then
    docker-compose ps
elif docker compose version &> /dev/null; then
    docker compose ps
else
    echo -e "${RED}❌ Docker Compose no disponible${NC}"
    exit 1
fi

echo ""
echo "🌐 Verificando servicios web..."

# Verificar servicios
failed_services=0

check_service "nginx" "http://localhost/health" "Nginx Health Check" || ((failed_services++))
check_service "frontend" "http://localhost" "Frontend Vue.js" || ((failed_services++))
check_service "backend" "http://localhost/api/docs" "Backend FastAPI" || ((failed_services++))
check_service "backend_plots" "http://localhost/plots/mnist_samples.png" "Backend Plots" || ((failed_services++))

echo ""
echo "📊 Resumen de verificación:"

if [ $failed_services -eq 0 ]; then
    echo -e "${GREEN}🎉 ¡Todos los servicios están funcionando correctamente!${NC}"
    echo ""
    echo "🌐 Acceder a la aplicación:"
    echo "   📱 Frontend: http://localhost"
    echo "   🔧 API: http://localhost/api/"
    echo "   📚 Docs API: http://localhost/api/docs"
    echo "   🧠 Visualización: http://localhost/neuromorphic-viz"
    echo "   🧪 Experimentos: http://localhost/experiments"
    echo "   📊 Resultados: http://localhost/results"
    echo "   📖 Guía de uso: http://localhost/user-guide"
    echo ""
    echo "💡 La plataforma está completamente funcional y lista para usar."
else
    echo -e "${YELLOW}⚠️  $failed_services servicios con problemas${NC}"
    echo ""
    echo "🔧 Solución de problemas:"
    echo "   1. Verificar logs: docker-compose logs -f"
    echo "   2. Reiniciar servicios: docker-compose restart"
    echo "   3. Reconstruir: docker-compose up --build"
    echo "   4. Verificar puertos: netstat -tulpn | grep :80"
fi

echo ""
echo "📞 Para soporte: ianeuromorfica@proton.me"
echo "💰 Donaciones BTC: bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5"