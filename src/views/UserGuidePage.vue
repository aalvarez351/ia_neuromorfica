<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="📚 Guía Completa de Uso">
          <template v-slot:subtitle>
            Aprende a sacar el máximo provecho de la IA Neuromórfica Democratizada
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <!-- Video Introduction Section -->
    <v-row id="video-intro">
      <v-col cols="12">
        <v-card color="primary" dark class="text-center">
          <v-card-title class="text-h4 py-4">
            🎬 Introducción a la IA Neuromórfica Democratizada
          </v-card-title>
          <v-card-text>
            <p class="text-h6 mb-4">Mira este video explicativo sobre cómo la IA neuromórfica revoluciona el acceso a la inteligencia artificial avanzada</p>

            <v-responsive class="mx-auto" max-width="800">
              <video
                controls
                preload="metadata"
                class="rounded-lg"
                style="width: 100%; max-height: 400px;"
              >
                <source src="/Mantis-Vue/red_neuromorfica.mp4" type="video/mp4">
                Tu navegador no soporta el elemento de video.
                <a href="/Mantis-Vue/red_neuromorfica.mp4" download>Descargar video</a>
              </video>
            </v-responsive>

            <v-alert type="info" class="mt-4">
              <v-icon class="mr-2">mdi-information</v-icon>
              <strong>¿Qué aprenderás en este video?</strong>
              <ul class="mt-2">
                <li>🔬 Cómo funciona la IA neuromórfica vs IA tradicional</li>
                <li>🧠 Simulación del cerebro humano con redes neuronales</li>
                <li>⚡ Eficiencia energética revolucionaria (90% menos consumo)</li>
                <li>🌍 Democratización: IA avanzada para todos, no solo para grandes empresas</li>
                <li>💬 Conversación natural con páginas web vía extensión de Chrome</li>
                <li>🔒 Privacidad total: todo corre en tu máquina local</li>
              </ul>
              <v-divider class="my-3"></v-divider>
              <div class="text-center">
                <v-btn color="primary" href="/red_neuromorfica.mp4" download class="mr-2">
                  <v-icon left>mdi-download</v-icon>
                  Descargar Video
                </v-btn>
                <v-btn color="secondary" href="#chrome-extension">
                  <v-icon left>mdi-google-chrome</v-icon>
                  Ver Extensión
                </v-btn>
              </div>
            </v-alert>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Quick Start Section -->
    <v-row>
      <v-col cols="12">
        <v-card color="primary" dark>
          <v-card-title class="text-h4 text-center py-4">
            🚀 Inicio Rápido en 5 Minutos
          </v-card-title>
          <v-card-text>
            <v-timeline density="compact">
              <v-timeline-item>
                <template v-slot:icon>
                  <v-icon>mdi-web</v-icon>
                </template>
                <v-card>
                  <v-card-title class="text-h6">1. Accede a la Plataforma</v-card-title>
                  <v-card-text>
                    <p>Abre tu navegador y ve a <code>http://localhost:5173/Mantis-Vue/</code></p>
                    <p><strong>Requisitos:</strong> Navegador moderno (Chrome, Firefox, Edge)</p>
                  </v-card-text>
                </v-card>
              </v-timeline-item>

              <v-timeline-item>
                <template v-slot:icon>
                  <v-icon>mdi-brain</v-icon>
                </template>
                <v-card>
                  <v-card-title class="text-h6">2. Explora el Cerebro Artificial</v-card-title>
                  <v-card-text>
                    <p>Haz clic en "Ver Cerebro Artificial" en la página principal</p>
                    <p>Observa cómo las neuronas se activan en tiempo real</p>
                    <p><strong>Pro tip:</strong> Haz clic en neuronas individuales para activarlas manualmente</p>
                  </v-card-text>
                </v-card>
              </v-timeline-item>

              <v-timeline-item>
                <template v-slot:icon>
                  <v-icon>mdi-flask</v-icon>
                </template>
                <v-card>
                  <v-card-title class="text-h6">3. Ejecuta tu Primer Experimento</v-card-title>
                  <v-card-text>
                    <p>Ve a "Experimentos" en el menú lateral</p>
                    <p>Haz clic en "Ejecutar Baseline" o "Ejecutar SNN"</p>
                    <p>Espera 2-3 segundos para ver los resultados</p>
                  </v-card-text>
                </v-card>
              </v-timeline-item>

              <v-timeline-item>
                <template v-slot:icon>
                  <v-icon>mdi-chart-bar</v-icon>
                </template>
                <v-card>
                  <v-card-title class="text-h6">4. Analiza los Resultados</v-card-title>
                  <v-card-text>
                    <p>Ve a "Resultados" para ver gráficos detallados</p>
                    <p>Observa precisión, tiempo de entrenamiento y consumo energético</p>
                    <p><strong>Insight:</strong> Compara MLP vs SNN para entender diferencias</p>
                  </v-card-text>
                </v-card>
              </v-timeline-item>

              <v-timeline-item>
                <template v-slot:icon>
                  <v-icon>mdi-home</v-icon>
                </template>
                <v-card>
                  <v-card-title class="text-h6">5. Análisis Inmobiliario Real</v-card-title>
                  <v-card-text>
                    <p>Ve a "Análisis Inmobiliario" para ver aplicación práctica</p>
                    <p>Observa cómo la IA identifica oportunidades de $6K-21K en propiedades</p>
                    <p><strong>Resultado:</strong> TOP 5 mejores ofertas identificadas automáticamente</p>
                  </v-card-text>
                </v-card>
              </v-timeline-item>
            </v-timeline>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Advanced Usage Section -->
    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title class="text-h4 text-center py-4">
            🎯 Uso Avanzado y Mejores Prácticas
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-primary">🔬 Experimentos Científicos</v-card-title>
                  <v-card-text>
                    <h4>Para Investigadores:</h4>
                    <ol>
                      <li><strong>Compara Modelos:</strong> Ejecuta Baseline vs SNN múltiples veces</li>
                      <li><strong>Analiza Eficiencia:</strong> Observa reducción energética del 90%</li>
                      <li><strong>Estudia Patrones:</strong> Ve cómo SNN aprende de manera diferente</li>
                      <li><strong>Documenta Resultados:</strong> Usa métricas para papers científicos</li>
                    </ol>
                    <v-alert type="info" class="mt-3">
                      <strong>💡 Pro:</strong> Los resultados incluyen MAE, R² y tiempos de inferencia para análisis cuantitativo
                    </v-alert>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-success">💼 Aplicaciones Empresariales</v-card-title>
                  <v-card-text>
                    <h4>Para Empresas:</h4>
                    <ol>
                      <li><strong>Evalúa Eficiencia:</strong> Compara costos energéticos</li>
                      <li><strong>Prueba Escalabilidad:</strong> De 10 a 10,000+ neuronas</li>
                      <li><strong>Identifica Casos de Uso:</strong> Detección de anomalías, predicción</li>
                      <li><strong>Mide ROI:</strong> Ahorro energético vs costo computacional</li>
                    </ol>
                    <v-alert type="success" class="mt-3">
                      <strong>💰 ROI Típico:</strong> 70-90% reducción en costos energéticos para inferencia
                    </v-alert>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>

            <v-row class="mt-4">
              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-warning">🎓 Uso Educativo</v-card-title>
                  <v-card-text>
                    <h4>Para Estudiantes:</h4>
                    <ol>
                      <li><strong>Visualiza Conceptos:</strong> Ve neuronas "pensando" en tiempo real</li>
                      <li><strong>Experimenta:</strong> Modifica parámetros y observa cambios</li>
                      <li><strong>Aprende SNN:</strong> Compara con redes tradicionales</li>
                      <li><strong>Proyectos Finales:</strong> Usa para tesis o proyectos de grado</li>
                    </ol>
                    <v-alert type="warning" class="mt-3">
                      <strong>📚 Recursos:</strong> Incluye explicaciones detalladas de algoritmos y arquitectura
                    </v-alert>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-error">🏠 Análisis Inmobiliario</v-card-title>
                  <v-card-text>
                    <h4>Para Inversionistas:</h4>
                    <ol>
                      <li><strong>Carga tus Datos:</strong> Excel/CSV con propiedades locales</li>
                      <li><strong>Identifica Oportunidades:</strong> IA encuentra subvaluadas</li>
                      <li><strong>Analiza Tendencias:</strong> Precios por distrito y tipo</li>
                      <li><strong>Maximiza Retornos:</strong> Invierte en propiedades con mayor descuento</li>
                    </ol>
                    <v-alert type="error" class="mt-3">
                      <strong>💎 Resultado Real:</strong> Identificó ahorros de $6,625 - $21,528 en Panamá
                    </v-alert>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Optimization Guide Section -->
    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title class="text-h4 text-center py-4">
            ⚡ Guía de Optimización y Troubleshooting
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="success" dark>
                  <v-card-title>🚀 Maximiza Rendimiento</v-card-title>
                  <v-card-text>
                    <h4>Consejos para Mejor Experiencia:</h4>
                    <ul>
                      <li><strong>Navegador:</strong> Usa Chrome/Firefox para mejor rendimiento</li>
                      <li><strong>Conexión:</strong> Backend debe estar ejecutándose en puerto 8001</li>
                      <li><strong>Espera:</strong> Experimentos toman 2-3 segundos de procesamiento</li>
                      <li><strong>Interacción:</strong> Haz clic en neuronas para ver propagación</li>
                      <li><strong>Repetición:</strong> Ejecuta múltiples veces para ver variabilidad</li>
                    </ul>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4" color="warning" dark>
                  <v-card-title>🔧 Solución de Problemas</v-card-title>
                  <v-card-text>
                    <h4>Problemas Comunes:</h4>
                    <div class="mb-3">
                      <strong>❌ Experimentos no responden:</strong>
                      <p>Verifica que el backend Python esté ejecutándose</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ Visualización lenta:</strong>
                      <p>Cierra otras pestañas del navegador</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ Gráficos no cargan:</strong>
                      <p>Backend debe estar sirviendo archivos en /plots</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ Neuronas no se activan:</strong>
                      <p>Haz clic en "Iniciar Simulación" primero</p>
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Best Practices Section -->
    <v-row>
      <v-col cols="12">
        <v-card color="info" dark>
          <v-card-title class="text-h4 text-center py-4">
            🏆 Mejores Prácticas para Máximo Valor
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="4">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-info">🔄 Sesiones Interactivas</v-card-title>
                  <v-card-text>
                    <p><strong>Duración óptima:</strong> 15-30 minutos por sesión</p>
                    <p><strong>Frecuencia:</strong> 2-3 veces por semana</p>
                    <p><strong>Beneficio:</strong> Mejor comprensión gradual</p>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="4">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-success">📊 Análisis Comparativo</v-card-title>
                  <v-card-text>
                    <p><strong>Método:</strong> Ejecuta mismo experimento 5+ veces</p>
                    <p><strong>Observa:</strong> Variabilidad y consistencia</p>
                    <p><strong>Conclusión:</strong> SNN más eficiente energéticamente</p>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="4">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-warning">🎯 Aplicaciones Prácticas</v-card-title>
                  <v-card-text>
                    <p><strong>Enfoque:</strong> Conecta teoría con casos reales</p>
                    <p><strong>Ejemplo:</strong> Análisis inmobiliario panameño</p>
                    <p><strong>Resultado:</strong> Ahorros reales identificados</p>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>

            <v-divider class="my-4"></v-divider>

            <v-alert type="success" class="text-center">
              <v-icon size="32" class="mr-2">mdi-lightbulb-on</v-icon>
              <strong>💡 Tip Final:</strong> La IA neuromórfica no reemplaza la intuición humana, sino que la amplifica.
              Usa los resultados como guía para tomar decisiones más informadas.
            </v-alert>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Chrome Extension Section -->
    <v-row id="chrome-extension">
      <v-col cols="12">
        <v-card color="purple" dark>
          <v-card-title class="text-h4 text-center py-4">
            🧠💬 Extensión de Chrome - Chat Neuromórfico con Páginas Web
          </v-card-title>
          <v-card-text>
            <v-alert type="info" class="mb-4">
              <strong>🚀 NUEVO:</strong> Ahora puedes conversar con la IA neuromórfica sobre cualquier página web usando voz y texto directamente desde tu navegador.
            </v-alert>

            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-purple">🎯 ¿Qué hace la Extensión?</v-card-title>
                  <v-card-text>
                    <ul>
                      <li><strong>📄 Lee Páginas Web:</strong> Extrae automáticamente el texto de cualquier sitio</li>
                      <li><strong>🗣️ Chat por Voz:</strong> Habla con la IA en español sobre el contenido</li>
                      <li><strong>🧠 IA Local:</strong> Procesamiento con modelos SNN-MLP híbridos</li>
                      <li><strong>🔒 Privacidad Total:</strong> Todo corre en tu máquina, no en la nube</li>
                      <li><strong>⚡ Respuestas Inteligentes:</strong> Análisis profundo del contenido web</li>
                    </ul>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-success">💰 Democratización</v-card-title>
                  <v-card-text>
                    <h4>Acceso por $100:</h4>
                    <p>Deposita a BTC: <code>bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5</code></p>
                    <p><strong>Beneficios incluidos:</strong></p>
                    <ul>
                      <li>Extensión completa de Chrome</li>
                      <li>Servidor IA neuromórfica local</li>
                      <li>Contenedor Docker listo para usar</li>
                      <li>Soporte técnico vía email</li>
                      <li>Actualizaciones gratuitas</li>
                    </ul>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>

            <v-divider class="my-4"></v-divider>

            <v-card class="pa-4" outlined>
              <v-card-title class="text-h5">📋 Guía de Instalación Paso a Paso</v-card-title>
              <v-card-text>
                <v-timeline density="compact">
                  <v-timeline-item>
                    <template v-slot:icon>
                      <v-icon>mdi-bitcoin</v-icon>
                    </template>
                    <v-card>
                      <v-card-title class="text-h6">1. Compra el Acceso</v-card-title>
                      <v-card-text>
                        <p>Deposita $100 USD a la wallet BTC: <code>bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5</code></p>
                        <p>Envía comprobante a: <code>ianeuromorfica@proton.me</code></p>
                        <p>Recibirás el enlace de descarga completo</p>
                      </v-card-text>
                    </v-card>
                  </v-timeline-item>

                  <v-timeline-item>
                    <template v-slot:icon>
                      <v-icon>mdi-download</v-icon>
                    </template>
                    <v-card>
                      <v-card-title class="text-h6">2. Descarga el Proyecto</v-card-title>
                      <v-card-text>
                        <p>Descarga el archivo ZIP completo con:</p>
                        <ul>
                          <li>Servidor Python con IA neuromórfica</li>
                          <li>Extensión de Chrome empaquetada</li>
                          <li>Contenedor Docker listo</li>
                          <li>Documentación completa</li>
                        </ul>
                      </v-card-text>
                    </v-card>
                  </v-timeline-item>

                  <v-timeline-item>
                    <template v-slot:icon>
                      <v-icon>mdi-play</v-icon>
                    </template>
                    <v-card>
                      <v-card-title class="text-h6">3. Ejecuta el Servidor Local</v-card-title>
                      <v-card-text>
                        <pre class="bg-grey-lighten-4 pa-2 rounded"><code>cd ia_neuromorfica
python web/app.py</code></pre>
                        <p>El servidor se ejecutará en <code>http://localhost:8000</code></p>
                        <p>Verifica que esté funcionando: <code>curl http://localhost:8000/health</code></p>
                      </v-card-text>
                    </v-card>
                  </v-timeline-item>

                  <v-timeline-item>
                    <template v-slot:icon>
                      <v-icon>mdi-google-chrome</v-icon>
                    </template>
                    <v-card>
                      <v-card-title class="text-h6">4. Instala la Extensión</v-card-title>
                      <v-card-text>
                        <ol>
                          <li>Abre Chrome y ve a <code>chrome://extensions/</code></li>
                          <li>Activa "Modo desarrollador" (esquina superior derecha)</li>
                          <li>Haz clic en "Cargar descomprimida"</li>
                          <li>Selecciona la carpeta <code>chrome_extension</code> del proyecto</li>
                          <li>La extensión aparecerá en la barra de herramientas</li>
                        </ol>
                      </v-card-text>
                    </v-card>
                  </v-timeline-item>

                  <v-timeline-item>
                    <template v-slot:icon>
                      <v-icon>mdi-chat</v-icon>
                    </template>
                    <v-card>
                      <v-card-title class="text-h6">5. ¡Comienza a Conversar!</v-card-title>
                      <v-card-text>
                        <ol>
                          <li>Abre cualquier página web</li>
                          <li>Haz clic en el ícono de la extensión (🧠)</li>
                          <li>Haz clic en "Analizar Página"</li>
                          <li>Habla o escribe preguntas sobre el contenido</li>
                          <li>La IA neuromórfica responderá con voz</li>
                        </ol>
                      </v-card-text>
                    </v-card>
                  </v-timeline-item>
                </v-timeline>
              </v-card-text>
            </v-card>

            <v-divider class="my-4"></v-divider>

            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-warning">🔧 Características Técnicas</v-card-title>
                  <v-card-text>
                    <h4>Arquitectura:</h4>
                    <ul>
                      <li><strong>Frontend:</strong> JavaScript + Web Speech API</li>
                      <li><strong>Backend:</strong> FastAPI + Python</li>
                      <li><strong>IA:</strong> Modelos SNN-MLP híbridos</li>
                      <li><strong>Procesamiento:</strong> Local (sin nube)</li>
                      <li><strong>Idioma:</strong> Español nativo</li>
                    </ul>

                    <h4>Requisitos:</h4>
                    <ul>
                      <li>Chrome/Edge/Firefox moderno</li>
                      <li>Python 3.8+</li>
                      <li>4GB RAM mínimo</li>
                      <li>Micrófono para voz</li>
                    </ul>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title class="text-error">🚨 Solución de Problemas</v-card-title>
                  <v-card-text>
                    <h4>Problemas Comunes:</h4>
                    <div class="mb-3">
                      <strong>❌ "Conexión fallida":</strong>
                      <p>Verifica que el servidor esté ejecutándose en puerto 8000</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ "Voz no funciona":</strong>
                      <p>Otorga permisos de micrófono y usa Chrome</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ "Texto no se extrae":</strong>
                      <p>Recarga la página y verifica que no sea SPA</p>
                    </div>
                    <div class="mb-3">
                      <strong>❌ "IA no responde":</strong>
                      <p>Espera 2-3 segundos, el procesamiento es intensivo</p>
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>

            <v-alert type="success" class="mt-4">
              <v-icon class="mr-2">mdi-rocket</v-icon>
              <strong>🎉 ¡La democratización de la IA neuromórfica está aquí!</strong>
              <p>Ahora cualquier persona puede tener acceso a IA avanzada que "lee" y entiende páginas web, todo ejecutándose localmente para máxima privacidad y control.</p>
            </v-alert>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Call to Action -->
    <v-row>
      <v-col cols="12">
        <v-card color="secondary" dark class="text-center">
          <v-card-title class="text-h4 py-4">
            🎉 ¡Comienza tu Viaje Neuromórfico Ahora!
          </v-card-title>
          <v-card-text>
            <p class="text-h6 mb-4">Has completado la guía completa. Ahora tienes todo el conocimiento para usar la plataforma de manera efectiva.</p>
            <v-btn size="x-large" color="secondary" class="ma-2" href="#video-intro">
              <v-icon left>mdi-video</v-icon>
              Ver Video Explicativo
            </v-btn>
            <v-btn size="x-large" color="primary" class="ma-2" to="/neuromorphic-viz">
              <v-icon left>mdi-brain</v-icon>
              Explorar Cerebro Artificial
            </v-btn>
            <v-btn size="x-large" color="success" class="ma-2" to="/experiments">
              <v-icon left>mdi-flask</v-icon>
              Ejecutar Experimentos
            </v-btn>
            <v-btn size="x-large" color="warning" class="ma-2" to="/real-estate">
              <v-icon left>mdi-home</v-icon>
              Análisis Inmobiliario
            </v-btn>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import UiTitleCard from '@/components/shared/UiTitleCard.vue'
</script>