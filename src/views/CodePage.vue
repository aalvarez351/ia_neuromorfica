<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="Código Fuente del Proyecto">
          <template v-slot:subtitle>
            Explora la implementación de los modelos y simuladores neuromórficos
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Modelos</v-card-title>
          <v-card-text>
            <v-list>
              <v-list-item>
                <v-list-item-title>MLP Baseline</v-list-item-title>
                <v-list-item-subtitle>Modelo tradicional para comparación</v-list-item-subtitle>
              </v-list-item>
              <v-list-item>
                <v-list-item-title>SNN Híbrido</v-list-item-title>
                <v-list-item-subtitle>Modelo spiking neural network + MLP</v-list-item-subtitle>
              </v-list-item>
            </v-list>
          </v-card-text>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card>
          <v-card-title>Simuladores</v-card-title>
          <v-card-text>
            <v-list>
              <v-list-item>
                <v-list-item-title>Custom Encoders</v-list-item-title>
                <v-list-item-subtitle>Codificadores personalizados para SNN</v-list-item-subtitle>
              </v-list-item>
              <v-list-item>
                <v-list-item-title>Utilidades</v-list-item-title>
                <v-list-item-subtitle>Data loader, métricas, monitoreo energético</v-list-item-subtitle>
              </v-list-item>
            </v-list>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12">
        <v-card>
          <v-card-title>Scripts de Experimentos</v-card-title>
          <v-card-text>
            <v-list>
              <v-list-item>
                <v-list-item-title>run_baseline.py</v-list-item-title>
                <v-list-item-subtitle>Ejecuta el experimento baseline MLP</v-list-item-subtitle>
              </v-list-item>
              <v-list-item>
                <v-list-item-title>run_snn_simulation.py</v-list-item-title>
                <v-list-item-subtitle>Ejecuta el experimento SNN híbrido</v-list-item-subtitle>
              </v-list-item>
              <v-list-item>
                <v-list-item-title>benchmark.py</v-list-item-title>
                <v-list-item-subtitle>Compara rendimiento de modelos</v-list-item-subtitle>
              </v-list-item>
            </v-list>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import UiTitleCard from '@/components/shared/UiTitleCard.vue'
</script>