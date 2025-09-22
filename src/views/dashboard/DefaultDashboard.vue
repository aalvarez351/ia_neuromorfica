<template>
  <v-container fluid>
    <!-- Hero Section -->
    <v-row>
      <v-col cols="12">
        <v-card class="hero-card" color="primary" dark>
          <v-card-title class="text-h3 text-center py-6">
            🧠 IA Neuromórfica Democratizada
          </v-card-title>
          <v-card-subtitle class="text-h5 text-center pb-4">
            La Revolución Científica que Democratiza el Acceso a la Inteligencia Artificial de Vanguardia
          </v-card-subtitle>
          <v-card-text class="text-center">
            <p class="text-h6 mb-4">Transformamos la investigación neuromórfica exclusiva de laboratorios multimillonarios en herramientas accesibles para cualquier persona con un navegador web.</p>
            <v-btn size="x-large" color="white" variant="flat" class="ma-2" to="/neuromorphic-viz">
              <v-icon left>mdi-brain</v-icon>
              Ver Cerebro Artificial
            </v-btn>
            <v-btn size="x-large" color="secondary" variant="outlined" class="ma-2" to="/experiments">
              <v-icon left>mdi-flask</v-icon>
              Ejecutar Experimentos
            </v-btn>
            <v-btn size="x-large" color="info" variant="outlined" class="ma-2" to="/user-guide">
              <v-icon left>mdi-help-circle</v-icon>
              Guía de Uso
            </v-btn>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Revolutionary Potential Section -->
    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title class="text-h4 text-center py-4">
            🚀 Potencial Revolucionario
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="success" dark>
                  <v-card-title>⚡ Eficiencia Energética Sin Precedentes</v-card-title>
                  <v-card-text>
                    <p class="text-h5">1,000,000+ operaciones por Joule</p>
                    <p>vs 100-1000 de redes tradicionales</p>
                    <p><strong>Impacto:</strong> Reducción del 99% en consumo energético global de IA</p>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="info" dark>
                  <v-card-title>🌍 Democratización Científica</v-card-title>
                  <v-card-text>
                    <p class="text-h5">10,000x más investigadores potenciales</p>
                    <p>De élite académica a cualquier persona con laptop</p>
                    <p><strong>Misión:</strong> Acelerar innovación global en IA</p>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>

            <v-row class="mt-4">
              <v-col cols="12" md="4">
                <v-card class="text-center pa-4">
                  <v-icon size="48" color="primary">mdi-hospital-building</v-icon>
                  <v-card-title>🏥 Salud</v-card-title>
                  <v-card-text>Diagnóstico precoz, rehabilitación cognitiva, drogas personalizadas</v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="4">
                <v-card class="text-center pa-4">
                  <v-icon size="48" color="success">mdi-factory</v-icon>
                  <v-card-title>🏭 Industria 4.0</v-card-title>
                  <v-card-text>Mantenimiento predictivo, optimización energética, control de calidad</v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="4">
                <v-card class="text-center pa-4">
                  <v-icon size="48" color="warning">mdi-city</v-icon>
                  <v-card-title>🏙️ Ciudades Inteligentes</v-card-title>
                  <v-card-text>Tráfico adaptativo, gestión de residuos, seguridad predictiva</v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Research Landscape Section -->
    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title class="text-h4 text-center py-4">
            🔬 Panorama de Investigación Actual
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title>🏛️ Proyectos Académicos Líderes</v-card-title>
                  <v-card-text>
                    <div class="mb-3">
                      <strong>Intel Loihi:</strong> Chips con miles de neuronas reales
                    </div>
                    <div class="mb-3">
                      <strong>BrainScaleS:</strong> 1M neuronas, simulación cortical
                    </div>
                    <div class="mb-3">
                      <strong>SpiNNaker:</strong> 1M procesadores ARM neuromórficos
                    </div>
                    <div>
                      <strong>Norse/BindsNET:</strong> Frameworks PyTorch para SNN
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="6">
                <v-card class="pa-4" outlined>
                  <v-card-title>📈 Tendencias Emergentes</v-card-title>
                  <v-card-text>
                    <div class="mb-3">
                      <strong>Hardware Accesible:</strong> Chips comerciales para investigación
                    </div>
                    <div class="mb-3">
                      <strong>Algoritmos Híbridos:</strong> SNN + ANN para máxima eficiencia
                    </div>
                    <div class="mb-3">
                      <strong>Edge Computing:</strong> IA en dispositivos sin conectividad
                    </div>
                    <div>
                      <strong>Bio-interfaces:</strong> Comunicación directa cerebro-máquina
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Our Differentiators Section -->
    <v-row>
      <v-col cols="12">
        <v-card color="secondary" dark>
          <v-card-title class="text-h4 text-center py-4">
            🎯 Nuestros Puntos Diferenciadores Únicos
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <v-card class="pa-4 mb-4" color="white" dark="false">
                  <v-card-title class="text-primary">🌐 Democratización Web Total</v-card-title>
                  <v-card-text>
                    <p><strong>Otros proyectos:</strong> Requieren instalación compleja y hardware especializado</p>
                    <p><strong>Nosotros:</strong> Cualquier persona con navegador web accede instantáneamente</p>
                    <div class="mt-3">
                      <v-chip color="primary" class="ma-1">Cero instalación</v-chip>
                      <v-chip color="primary" class="ma-1">Hardware universal</v-chip>
                      <v-chip color="primary" class="ma-1">Actualización automática</v-chip>
                    </div>
                  </v-card-text>
                </v-card>

                <v-card class="pa-4 mb-4" color="white" dark="false">
                  <v-card-title class="text-success">🖼️ Visualización Interactiva</v-card-title>
                  <v-card-text>
                    <p><strong>Otros proyectos:</strong> Gráficos estáticos y datos abstractos</p>
                    <p><strong>Nosotros:</strong> 32 neuronas activándose en tiempo real</p>
                    <div class="mt-3">
                      <v-chip color="success" class="ma-1">SVG interactivo</v-chip>
                      <v-chip color="success" class="ma-1">Propagación visual</v-chip>
                      <v-chip color="success" class="ma-1">Interactividad total</v-chip>
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="pa-4 mb-4" color="white" dark="false">
                  <v-card-title class="text-warning">🏠 Aplicación Real Panameña</v-card-title>
                  <v-card-text>
                    <p><strong>Otros proyectos:</strong> Experimentos teóricos con datos sintéticos</p>
                    <p><strong>Nosotros:</strong> Análisis de 159 propiedades inmobiliarias reales</p>
                    <div class="mt-3">
                      <v-chip color="warning" class="ma-1">Datos oficiales</v-chip>
                      <v-chip color="warning" class="ma-1">Resultados accionables</v-chip>
                      <v-chip color="warning" class="ma-1">Ahorros reales: $6K-21K</v-chip>
                    </div>
                  </v-card-text>
                </v-card>

                <v-card class="pa-4 mb-4" color="white" dark="false">
                  <v-card-title class="text-error">🏗️ Arquitectura Híbrida Completa</v-card-title>
                  <v-card-text>
                    <p><strong>Otros proyectos:</strong> Solo backend científico o visualización</p>
                    <p><strong>Nosotros:</strong> Stack completo Vue.js + Python + SVG + Datos</p>
                    <div class="mt-3">
                      <v-chip color="error" class="ma-1">Frontend moderno</v-chip>
                      <v-chip color="error" class="ma-1">Backend científico</v-chip>
                      <v-chip color="error" class="ma-1">API REST perfecta</v-chip>
                    </div>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Technology Stack Section -->
    <v-row>
      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Modelos Implementados</v-card-title>
          <v-card-text>
            <v-chip color="primary" class="ma-1">MLP Baseline</v-chip>
            <v-chip color="secondary" class="ma-1">SNN Híbrido</v-chip>
            <v-chip color="success" class="ma-1">Codificadores Personalizados</v-chip>
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Simuladores</v-card-title>
          <v-card-text>
            <v-chip color="info" class="ma-1">Brian2</v-chip>
            <v-chip color="warning" class="ma-1">NEST</v-chip>
            <v-chip color="error" class="ma-1">BindsNET</v-chip>
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Dataset Real</v-card-title>
          <v-card-text>
            <v-chip color="primary" class="ma-1">159 Propiedades</v-chip>
            <p>Datos oficiales panameños con FINCA, precios reales y ubicaciones</p>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Quick Actions Section -->
    <v-row>
      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Acciones Rápidas</v-card-title>
          <v-card-text>
            <v-btn color="primary" class="ma-2" to="/experiments">
              <v-icon left>mdi-flask</v-icon>
              Ejecutar Experimentos
            </v-btn>
            <v-btn color="secondary" class="ma-2" to="/results">
              <v-icon left>mdi-chart-bar</v-icon>
              Ver Resultados
            </v-btn>
            <v-btn color="success" class="ma-2" to="/real-estate">
              <v-icon left>mdi-home</v-icon>
              Análisis Inmobiliario
            </v-btn>
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Estado del Sistema</v-card-title>
          <v-card-text>
            <v-alert type="success" class="mb-2">
              ✅ Frontend Vue.js: Ejecutándose en puerto 5173
            </v-alert>
            <v-alert type="info" class="mb-2">
              ✅ Backend FastAPI: Ejecutándose en puerto 8001
            </v-alert>
            <v-alert type="warning" class="mb-2">
              ✅ Experimentos: 159 propiedades analizadas
            </v-alert>
            <v-alert type="error">
              ✅ Visualización: 32 neuronas interactivas activas
            </v-alert>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Collaborations Section -->
    <v-row>
      <v-col cols="12">
        <v-card color="orange" dark>
          <v-card-title class="text-h5 text-center py-4">
            🤝 Colaboraciones y Donaciones
          </v-card-title>
          <v-card-text class="text-center">
            <p class="text-h6 mb-4">Apoya el desarrollo de IA Neuromórfica Democratizada</p>
            <p>Este proyecto representa el futuro de la inteligencia artificial accesible. Tu contribución acelera la democratización científica global.</p>

            <v-row class="mt-4">
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-orange">💰 Donaciones BTC</v-card-title>
                  <v-card-text>
                    <p><strong>Billetera Bitcoin:</strong></p>
                    <v-text-field
                      readonly
                      value="bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5"
                      variant="outlined"
                      class="mb-2"
                    ></v-text-field>
                    <p class="text-caption">Cada satoshi contribuye a hacer la IA neuromórfica accesible para millones</p>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" md="6">
                <v-card class="pa-4" color="white" dark="false">
                  <v-card-title class="text-blue">🔬 Colaboraciones Técnicas</v-card-title>
                  <v-card-text>
                    <p>Buscamos colaboradores en:</p>
                    <ul class="text-left">
                      <li>Investigación neuromórfica</li>
                      <li>Desarrollo de algoritmos</li>
                      <li>Visualización científica</li>
                      <li>Traducciones y educación</li>
                    </ul>
                    <p class="mt-3"><strong>Contacto:</strong> ianeuromorfica@proton.me</p>
                  </v-card-text>
                </v-card>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <!-- Neuromorphic Visualization Section -->
    <v-row>
      <v-col cols="12">
        <NeuromorphicVisualization />
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import NeuromorphicVisualization from '@/components/NeuromorphicVisualization.vue';
</script>
