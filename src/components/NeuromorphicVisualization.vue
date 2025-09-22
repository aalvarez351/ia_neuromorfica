<template>
  <div class="neuromorphic-container">
    <div class="visualization-header">
      <h3>🧠 Visualización de la Estructura Neuromórfica</h3>
      <p>Observa cómo las neuronas artificiales procesan la información en tiempo real</p>
    </div>

    <div class="controls">
      <v-btn @click="startAnimation" :disabled="isAnimating" color="primary" class="ma-2">
        <v-icon left>mdi-play</v-icon>
        Iniciar Simulación
      </v-btn>
      <v-btn @click="stopAnimation" :disabled="!isAnimating" color="error" class="ma-2">
        <v-icon left>mdi-stop</v-icon>
        Detener
      </v-btn>
      <v-btn @click="resetNetwork" color="secondary" class="ma-2">
        <v-icon left>mdi-refresh</v-icon>
        Reiniciar
      </v-btn>
    </div>

    <div class="network-container">
      <svg :width="svgWidth" :height="svgHeight" class="neural-network">
        <!-- Connections between neurons -->
        <g v-for="connection in connections" :key="`conn-${connection.from}-${connection.to}`">
          <line
            :x1="neurons[connection.from].x"
            :y1="neurons[connection.from].y"
            :x2="neurons[connection.to].x"
            :y2="neurons[connection.to].y"
            :stroke="connection.active ? '#4CAF50' : '#ddd'"
            :stroke-width="connection.active ? 3 : 1"
            class="connection"
          />
        </g>

        <!-- Neurons -->
        <g v-for="(neuron, index) in neurons" :key="`neuron-${index}`">
          <circle
            :cx="neuron.x"
            :cy="neuron.y"
            :r="neuron.radius"
            :fill="neuron.active ? '#4CAF50' : neuron.layer === 0 ? '#2196F3' : neuron.layer === layers - 1 ? '#FF9800' : '#9C27B0'"
            :stroke="neuron.active ? '#2E7D32' : '#666'"
            :stroke-width="neuron.active ? 3 : 1"
            class="neuron"
            @click="activateNeuron(index)"
          />
          <text
            :x="neuron.x"
            :y="neuron.y + 4"
            text-anchor="middle"
            :fill="neuron.active ? 'white' : '#333'"
            font-size="10"
            font-family="Arial, sans-serif"
          >
            {{ index }}
          </text>
        </g>

        <!-- Layer labels -->
        <text x="50" y="30" text-anchor="middle" fill="#666" font-size="12" font-weight="bold">Entrada</text>
        <text :x="svgWidth - 50" y="30" text-anchor="middle" fill="#666" font-size="12" font-weight="bold">Salida</text>
      </svg>
    </div>

    <div class="info-panel">
      <v-row>
        <v-col cols="12" md="4">
          <v-card class="info-card">
            <v-card-title class="text-h6">Estado de la Red</v-card-title>
            <v-card-text>
              <p><strong>Neuronas Activas:</strong> {{ activeNeuronsCount }}</p>
              <p><strong>Conexiones Activas:</strong> {{ activeConnectionsCount }}</p>
              <p><strong>Capas:</strong> {{ layers }}</p>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" md="4">
          <v-card class="info-card">
            <v-card-title class="text-h6">Procesamiento</v-card-title>
            <v-card-text>
              <p><strong>Patrón Actual:</strong> {{ currentPattern }}</p>
              <p><strong>Velocidad:</strong> {{ animationSpeed }}ms</p>
              <p><strong>Modo:</strong> {{ isAnimating ? 'Activo' : 'Pausado' }}</p>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" md="4">
          <v-card class="info-card">
            <v-card-title class="text-h6">Arquitectura</v-card-title>
            <v-card-text>
              <p><strong>Tipo:</strong> Red Neuronal Multicapa</p>
              <p><strong>Activación:</strong> Sigmoide</p>
              <p><strong>Aprendizaje:</strong> Backpropagation</p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

interface Neuron {
  x: number
  y: number
  radius: number
  active: boolean
  layer: number
}

interface Connection {
  from: number
  to: number
  active: boolean
}

const svgWidth = ref(800)
const svgHeight = ref(400)
const layers = ref(4)
const neuronsPerLayer = ref([8, 12, 8, 4])
const neurons = ref<Neuron[]>([])
const connections = ref<Connection[]>([])
const isAnimating = ref(false)
const animationSpeed = ref(500)
const currentPattern = ref('Esperando...')
const activeNeuronsCount = ref(0)
const activeConnectionsCount = ref(0)

let animationInterval: number | null = null

const initializeNetwork = () => {
  neurons.value = []
  connections.value = []

  // Create neurons
  let neuronIndex = 0
  for (let layer = 0; layer < layers.value; layer++) {
    const neuronsInLayer = neuronsPerLayer.value[layer]
    const layerX = (layer + 1) * (svgWidth.value / (layers.value + 1))

    for (let i = 0; i < neuronsInLayer; i++) {
      const layerY = (i + 1) * (svgHeight.value / (neuronsInLayer + 1))
      neurons.value.push({
        x: layerX,
        y: layerY,
        radius: 15,
        active: false,
        layer: layer
      })
      neuronIndex++
    }
  }

  // Create connections
  for (let layer = 0; layer < layers.value - 1; layer++) {
    const currentLayerStart = neuronsPerLayer.value.slice(0, layer).reduce((a, b) => a + b, 0)
    const nextLayerStart = currentLayerStart + neuronsPerLayer.value[layer]

    for (let i = 0; i < neuronsPerLayer.value[layer]; i++) {
      for (let j = 0; j < neuronsPerLayer.value[layer + 1]; j++) {
        connections.value.push({
          from: currentLayerStart + i,
          to: nextLayerStart + j,
          active: false
        })
      }
    }
  }
}

const activateNeuron = (index: number) => {
  neurons.value[index].active = !neurons.value[index].active
  updateActiveCounts()
}

const propagateSignal = () => {
  // Reset all activations
  neurons.value.forEach(neuron => neuron.active = false)
  connections.value.forEach(conn => conn.active = false)

  // Activate input layer neurons randomly
  const inputLayerSize = neuronsPerLayer.value[0]
  const activeInputs = Math.floor(Math.random() * 3) + 2 // 2-4 active inputs

  for (let i = 0; i < activeInputs; i++) {
    const randomIndex = Math.floor(Math.random() * inputLayerSize)
    neurons.value[randomIndex].active = true
  }

  // Propagate through layers
  for (let layer = 0; layer < layers.value - 1; layer++) {
    const currentLayerStart = neuronsPerLayer.value.slice(0, layer).reduce((a, b) => a + b, 0)
    const nextLayerStart = currentLayerStart + neuronsPerLayer.value[layer]

    // Activate connections from active neurons
    neurons.value.slice(currentLayerStart, currentLayerStart + neuronsPerLayer.value[layer])
      .forEach((neuron, i) => {
        if (neuron.active) {
          // Activate some connections to next layer
          const connectionsFromThis = connections.value.filter(conn => conn.from === currentLayerStart + i)
          const activeConnections = Math.floor(Math.random() * 3) + 1 // 1-3 connections

          for (let j = 0; j < activeConnections; j++) {
            const randomConnIndex = Math.floor(Math.random() * connectionsFromThis.length)
            connectionsFromThis[randomConnIndex].active = true

            // Activate target neuron
            const targetNeuronIndex = connectionsFromThis[randomConnIndex].to
            neurons.value[targetNeuronIndex].active = true
          }
        }
      })
  }

  updateActiveCounts()
  currentPattern.value = `Patrón ${Math.floor(Math.random() * 1000)}`
}

const updateActiveCounts = () => {
  activeNeuronsCount.value = neurons.value.filter(n => n.active).length
  activeConnectionsCount.value = connections.value.filter(c => c.active).length
}

const startAnimation = () => {
  if (isAnimating.value) return

  isAnimating.value = true
  animationInterval = setInterval(() => {
    propagateSignal()
  }, animationSpeed.value)
}

const stopAnimation = () => {
  isAnimating.value = false
  if (animationInterval) {
    clearInterval(animationInterval)
    animationInterval = null
  }
}

const resetNetwork = () => {
  stopAnimation()
  initializeNetwork()
  updateActiveCounts()
  currentPattern.value = 'Red reiniciada'
}

onMounted(() => {
  initializeNetwork()
})

onUnmounted(() => {
  stopAnimation()
})
</script>

<style scoped>
.neuromorphic-container {
  padding: 20px;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  border-radius: 15px;
  margin: 20px 0;
}

.visualization-header {
  text-align: center;
  margin-bottom: 20px;
}

.visualization-header h3 {
  color: #2c3e50;
  margin-bottom: 10px;
}

.visualization-header p {
  color: #7f8c8d;
  font-size: 14px;
}

.controls {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.network-container {
  background: white;
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

.neural-network {
  display: block;
  margin: 0 auto;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
}

.connection {
  transition: stroke 0.3s ease, stroke-width 0.3s ease;
}

.neuron {
  cursor: pointer;
  transition: fill 0.3s ease, stroke 0.3s ease, r 0.3s ease;
}

.neuron:hover {
  stroke-width: 3;
  r: 18;
}

.info-panel {
  margin-top: 20px;
}

.info-card {
  height: 100%;
}

.info-card .v-card-title {
  background: linear-gradient(45deg, #2196F3, #21CBF3);
  color: white;
  margin: -16px -16px 16px -16px;
  padding: 16px;
  border-radius: 8px 8px 0 0;
}
</style>