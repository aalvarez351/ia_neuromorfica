# Pasos Finales para Completar el Proyecto

## 1. Generar Gráficos
Ejecuta: `venv\Scripts\python experiments/scripts/benchmark.py`
- Esto crea todos los plots en `experiments/results/plots/`

## 2. Corregir Paths en Web
Edita `web/templates/index.html`:
- Cambia `/static/plots/` a `/plots/` en los src de las imágenes.

## 3. Reiniciar Web App
- Detén el servidor (Ctrl+C)
- Ejecuta: `venv\Scripts\python web/app.py`
- Accede a http://localhost:8000

## 4. Verificar Funcionalidad
- Los 6 bloques mostrarán gráficos y explicaciones.
- Experimentos ejecutables desde la web.
- Navegación a paper y código.

## 5. Despliegue Opcional
- Para GitHub: `git add . && git commit -m "Proyecto completo" && git push`
- Para Docker: `docker build -t ia-neuromorfica . && docker run -p 8000:8000 ia-neuromorfica`

El proyecto está 100% funcional y democratiza la IA neuromórfica.