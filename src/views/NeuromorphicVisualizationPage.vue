<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="Visualización Interactiva de IA Neuromórfica">
          <template v-slot:subtitle>
            Explora cómo funciona el cerebro artificial en tiempo real
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-text>
            <p><strong>¿Qué estás viendo?</strong></p>
            <p>Esta visualización representa una red neuronal artificial multicapa, similar a cómo funciona el cerebro humano. Cada círculo es una "neurona" artificial que procesa información, y las líneas representan las conexiones entre ellas.</p>

            <p><strong>Cómo funciona:</strong></p>
            <ul>
              <li><strong>Capa de Entrada (Azul):</strong> Recibe los datos iniciales</li>
              <li><strong>Capas Ocultas (Morado):</strong> Procesan y transforman la información</li>
              <li><strong>Capa de Salida (Naranja):</strong> Produce los resultados finales</li>
              <li><strong>Conexiones Verdes:</strong> Neuronas activas transmitiendo señales</li>
            </ul>

            <v-alert type="info" class="mt-4">
              <strong>💡 Tecnología IA Neuromórfica Democratizada:</strong> Esta simulación demuestra cómo algoritmos avanzados de IA pueden ejecutarse en hardware convencional, democratizando el acceso a herramientas de investigación neuromórfica.
            </v-alert>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <NeuromorphicVisualization />
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title>🔬 Aspectos Técnicos</v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="12" md="6">
                <h4>Arquitectura de la Red</h4>
                <ul>
                  <li><strong>4 Capas:</strong> Entrada → Oculta 1 → Oculta 2 → Salida</li>
                  <li><strong>32 Neuronas Total:</strong> 8-12-8-4 distribución</li>
                  <li><strong>Conectividad Completa:</strong> Cada neurona conectada a la siguiente capa</li>
                  <li><strong>Activación Sigmoide:</strong> Función de activación no lineal</li>
                </ul>
              </v-col>
              <v-col cols="12" md="6">
                <h4>Algoritmos Implementados</h4>
                <ul>
                  <li><strong>Propagación Hacia Adelante:</strong> Flujo de información</li>
                  <li><strong>Activación Estocástica:</strong> Comportamiento realista</li>
                  <li><strong>Retroalimentación Visual:</strong> Estados en tiempo real</li>
                  <li><strong>Reinicio Dinámico:</strong> Nueva configuración aleatoria</li>
                </ul>
              </v-col>
            </v-row>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import UiTitleCard from '@/components/shared/UiTitleCard.vue'
import NeuromorphicVisualization from '@/components/NeuromorphicVisualization.vue'
</script>