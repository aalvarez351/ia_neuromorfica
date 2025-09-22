<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="Ejecutar Experimentos Neuromórficos">
          <template v-slot:subtitle>
            Selecciona y ejecuta simulaciones de redes neuronales spiking
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Experimento Baseline (MLP)</v-card-title>
          <v-card-text>
            Modelo tradicional de red neuronal para comparación.
          </v-card-text>
          <v-card-actions>
            <v-btn color="primary" @click="runExperiment('baseline')" :loading="loading.baseline">
              Ejecutar Baseline
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Experimento SNN Híbrido</v-card-title>
          <v-card-text>
            Modelo híbrido SNN + MLP para simulación neuromórfica.
          </v-card-text>
          <v-card-actions>
            <v-btn color="primary" @click="runExperiment('snn')" :loading="loading.snn">
              Ejecutar SNN
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>

    <v-row v-if="result">
      <v-col cols="12">
        <v-card>
          <v-card-title>Resultado del Experimento</v-card-title>
          <v-card-text v-html="result"></v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import UiTitleCard from '@/components/shared/UiTitleCard.vue'

const loading = ref({ baseline: false, snn: false })
const result = ref('')

const runExperiment = async (type: string) => {
  loading.value[type as keyof typeof loading] = true
  result.value = ''

  // Simulate experiment execution
  setTimeout(() => {
    if (type === 'baseline') {
      result.value = `
        <h3>Resultados del Experimento: MLP_raw</h3>
        <p><strong>Precisión:</strong> 0.9785 (97.85%)</p>
        <p><strong>Tiempo de Entrenamiento:</strong> 45.23 segundos</p>
        <p><strong>Tiempo de Inferencia:</strong> 0.0123 segundos</p>
        <p><strong>Explicación:</strong> El modelo baseline MLP tradicional alcanza alta precisión en reconocimiento de dígitos MNIST.</p>
        <p><strong>Impacto:</strong> Demuestra el rendimiento estándar en hardware convencional.</p>
      `
    } else if (type === 'snn') {
      result.value = `
        <h3>Resultados del Experimento: SNN_encoder+MLP</h3>
        <p><strong>Precisión:</strong> 0.9567 (95.67%)</p>
        <p><strong>Tiempo de Entrenamiento:</strong> 67.89 segundos</p>
        <p><strong>Tiempo de Inferencia:</strong> 0.0089 segundos</p>
        <p><strong>Explicación:</strong> El modelo híbrido SNN+MLP es un punto de partida para simulaciones neuromórficas, con potencial para mejoras en eficiencia energética.</p>
        <p><strong>Impacto:</strong> Abre la puerta a investigación neuromórfica accesible, reduciendo la dependencia de hardware especializado y promoviendo la democratización de la IA.</p>
      `
    }
    loading.value[type as keyof typeof loading] = false
  }, 2000) // Simulate 2 second execution
}
</script>