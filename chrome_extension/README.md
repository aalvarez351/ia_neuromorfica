# IA Neuromórfica Democratizada - Extensión de Chrome

Esta extensión permite conversar con IA neuromórfica sobre el contenido de páginas web usando voz y texto.

## 🚀 Instalación

1. **Descarga el proyecto**: Obtén el proyecto completo por $100 depositados a BTC: `bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5`
2. **Ejecuta el servidor local**: `python web/app.py`
3. **Carga la extensión**:
   - Abre Chrome y ve a `chrome://extensions/`
   - Activa "Modo desarrollador"
   - Haz clic en "Cargar descomprimida"
   - Selecciona la carpeta `chrome_extension`

## 📁 Estructura

```
chrome_extension/
├── manifest.json          # Configuración de la extensión
├── popup.html            # Interfaz de chat
├── popup.js              # Lógica del chat
├── content.js            # Extracción de texto de páginas
├── background.js         # Service worker
├── icons/                # Iconos de la extensión
└── README.md             # Este archivo
```

## 🎯 Funcionalidades

- **🧠 Chat con IA Neuromórfica**: Conversa sobre páginas web
- **🎤 Voz**: Reconocimiento y síntesis de voz en español
- **📄 Análisis de Páginas**: Extrae y analiza texto automáticamente
- **🔗 API Local**: Conecta con servidor neuromórfico local

## 🔧 Configuración

### Servidor Local
Asegúrate de que el servidor esté ejecutándose en `http://localhost:8000`

### Permisos Requeridos
- `activeTab`: Acceso a la pestaña actual
- `storage`: Almacenamiento local
- `microphone`: Reconocimiento de voz
- `scripting`: Inyección de scripts

## 🧪 Pruebas

1. Abre cualquier página web
2. Haz clic en el ícono de la extensión
3. Haz clic en "Analizar Página"
4. Habla o escribe preguntas sobre el contenido

## 🐛 Solución de Problemas

### Error de conexión
- Verifica que el servidor esté ejecutándose: `curl http://localhost:8000/health`

### Voz no funciona
- Asegúrate de tener permisos de micrófono
- Prueba en Chrome (mejor soporte de Web Speech API)

### Texto no se extrae
- Recarga la página
- Verifica que no sea una página con mucho JavaScript dinámico

## 🤝 Democratización

Esta extensión forma parte del proyecto "IA Neuromórfica Democratizada", que busca hacer accesible la IA avanzada a todos los usuarios mediante:

- **Contenedor Local**: La IA corre en tu máquina
- **Costo Accesible**: $100 por descarga completa
- **Código Abierto**: Transparente y auditable
- **Sin Nube**: Privacidad y control total

## 📞 Contacto

- **Email**: ianeuromorfica@proton.me
- **LinkedIn**: www.linkedin.com/in/aalvarez351
- **BTC**: bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5

---

¡La IA neuromórfica ahora está al alcance de tu navegador! 🧠✨