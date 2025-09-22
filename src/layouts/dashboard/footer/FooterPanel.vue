<script setup lang="ts">
import { shallowRef } from 'vue';

const footerLink = shallowRef([
  {
    title: 'Sobre IA Neuromórfica',
    href: '/user-guide#video-intro'
  },
  {
    title: 'Extensión Chrome',
    href: '/user-guide#chrome-extension'
  },
  {
    title: 'Análisis Inmobiliario',
    href: '/real-estate'
  }
]);
</script>
<template>
  <v-footer class="px-0 footer">
    <v-row justify="center" no-gutters>
      <v-col cols="8">
        <p class="text-caption mb-0">
          © 2025 <strong>IA Neuromórfica Democratizada</strong> - Desarrollado por
          <a href="https://www.linkedin.com/in/aalvarez351" target="_blank" rel="noopener noreferrer" class="text-primary">A. Alvarez</a> |
          <a href="mailto:ianeuromorfica@proton.me" class="text-primary">Contacto</a> |
          <span class="text-warning">💰 BTC: bc1qzuh8f7qzsk6guj0zdnw7urxfmmave5d37kz0m5</span>
        </p>
      </v-col>
      <v-col class="text-right" cols="4">
        <a v-for="(item, i) in footerLink" :key="i" :href="item.href" class="mx-2 text-caption text-primary">
          {{ item.title }}
        </a>
      </v-col>
    </v-row>
  </v-footer>
</template>
