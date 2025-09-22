#!/bin/bash

# Script de inicio para IA Neuromórfica Democratizada
# Uso: ./docker/start.sh

set -e

echo "🧠 Iniciando IA Neuromórfica Democratizada con Docker"
echo "======================================================"

# Verificar si Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker no está instalado. Por favor instala Docker primero."
    exit 1
fi

# Verificar si Docker Compose está disponible
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Error: Docker Compose no está disponible."
    exit 1
fi

echo "✅ Docker detectado"

# Crear directorios necesarios
echo "📁 Creando directorios necesarios..."
mkdir -p experiments/results/plots
mkdir -p experiments/results/reports
mkdir -p data

# Construir y iniciar contenedores
echo "🏗️ Construyendo e iniciando contenedores..."
if command -v docker-compose &> /dev/null; then
    docker-compose up --build -d
else
    docker compose up --build -d
fi

echo "⏳ Esperando a que los servicios estén listos..."
sleep 10

# Verificar estado de los contenedores
echo "🔍 Verificando estado de los contenedores..."
if command -v docker-compose &> /dev/null; then
    docker-compose ps
else
    docker compose ps
fi

echo ""
echo "🎉 ¡IA Neuromórfica Democratizada está ejecutándose!"
echo ""
echo "📱 Acceder a la aplicación:"
echo "   🌐 Frontend: http://localhost"
echo "   🔧 Backend API: http://localhost/api/"
echo "   📚 Documentación API: http://localhost/api/docs"
echo ""
echo "🛑 Para detener: docker-compose down"
echo "📊 Para ver logs: docker-compose logs -f"
echo ""
echo "💡 La primera carga puede tomar unos minutos mientras se construyen las imágenes."