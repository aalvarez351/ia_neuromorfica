<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <UiTitleCard title="Documentación del Proyecto">
          <template v-slot:subtitle>
            Accede a la documentación completa del proyecto IA Neuromórfica
          </template>
        </UiTitleCard>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Paper Científico</v-card-title>
          <v-card-text>
            Contribución académica completa sobre el proyecto.
          </v-card-text>
          <v-card-actions>
            <v-btn color="primary" href="http://localhost:8000/paper" target="_blank">
              Ver Paper
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>

      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Explicación Simple</v-card-title>
          <v-card-text>
            Introducción accesible al proyecto y conceptos neuromórficos.
          </v-card-text>
          <v-card-actions>
            <v-btn color="primary" @click="showSimpleExplanation">
              Ver Explicación
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>

      <v-col cols="12" md="4">
        <v-card>
          <v-card-title>Guía de Ejecución</v-card-title>
          <v-card-text>
            Instrucciones detalladas para instalar y ejecutar el proyecto.
          </v-card-text>
          <v-card-actions>
            <v-btn color="primary" @click="showExecutionGuide">
              Ver Guía
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>

    <v-row v-if="selectedDoc">
      <v-col cols="12">
        <v-card>
          <v-card-title>{{ selectedDoc.title }}</v-card-title>
          <v-card-text>
            <div v-html="selectedDoc.content"></div>
          </v-card-text>
          <v-card-actions>
            <v-btn @click="selectedDoc = null">Cerrar</v-btn>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import UiTitleCard from '@/components/shared/UiTitleCard.vue'

const selectedDoc = ref(null)

const showSimpleExplanation = () => {
  // In a real app, fetch from backend
  selectedDoc.value = {
    title: 'Explicación Simple',
    content: '<p>El proyecto IA Neuromórfica Democratizada busca hacer accesible la investigación en redes neuronales spiking para todos, sin necesidad de hardware especializado.</p><p>Utilizamos simuladores como Brian2 y NEST para crear modelos que imitan el comportamiento del cerebro humano en computadoras convencionales.</p>'
  }
}

const showExecutionGuide = () => {
  selectedDoc.value = {
    title: 'Guía de Ejecución',
    content: '<h3>Instalación</h3><p>1. Clona el repositorio</p><p>2. Instala las dependencias: pip install -r requirements.txt</p><p>3. Ejecuta el backend: python web/app.py</p><p>4. Ejecuta el frontend: npm run dev</p><h3>Ejecución de Experimentos</h3><p>Usa la interfaz web para ejecutar experimentos o ejecuta los scripts directamente.</p>'
  }
}
</script>