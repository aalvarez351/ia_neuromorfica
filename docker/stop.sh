#!/bin/bash

# Script de parada para IA Neuromórfica Democratizada
# Uso: ./docker/stop.sh

echo "🛑 Deteniendo IA Neuromórfica Democratizada..."

# Verificar si Docker Compose está disponible y detener contenedores
if command -v docker-compose &> /dev/null; then
    docker-compose down
elif docker compose version &> /dev/null; then
    docker compose down
else
    echo "❌ Error: Docker Compose no está disponible."
    exit 1
fi

echo "✅ Todos los contenedores detenidos."
echo "💡 Para reiniciar: ./docker/start.sh"