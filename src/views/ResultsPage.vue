<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="Resultados de Experimentos">
          <template v-slot:subtitle>
            Visualización de métricas y gráficos de rendimiento
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Comparación de Precisión</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/accuracy_comparison.png" alt="Accuracy Comparison" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Consumo de Energía</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/energy_consumption.png" alt="Energy Consumption" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Muestras MNIST</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/mnist_samples.png" alt="MNIST Samples" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Actividad de Spikes</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/spike_activity.png" alt="Spike Activity" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title>Métricas de Entrenamiento</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/training_metrics.png" alt="Training Metrics" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title>Tiempo de Entrenamiento</v-card-title>
          <v-card-text>
            <img src="/Mantis-Vue/training_time.png" alt="Training Time" style="width: 100%;" />
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import UiTitleCard from '@/components/shared/UiTitleCard.vue'
</script>