import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useLanguageStore = defineStore('language', () => {
  const currentLang = ref('es') // 'es' for Spanish, 'en' for English

  const toggleLanguage = () => {
    currentLang.value = currentLang.value === 'es' ? 'en' : 'es'
  }

  const setLanguage = (lang: string) => {
    if (lang === 'es' || lang === 'en') {
      currentLang.value = lang
    }
  }

  return {
    currentLang,
    toggleLanguage,
    setLanguage
  }
})