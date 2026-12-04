<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useNav } from '@slidev/client'
const { currentPage, total } = useNav()
const black = ref(false)
function onKey(e: KeyboardEvent) { if (e.key.toLowerCase() === 'b' || e.key === '.') black.value = !black.value }
onMounted(() => window.addEventListener('keydown', onKey))
onUnmounted(() => window.removeEventListener('keydown', onKey))
</script>
<template>
  <div style="position:absolute;right:18px;bottom:8px;font-size:14px;color:#b9b09c;font-family:var(--font)">{{ currentPage }} / {{ total }}</div>
  <div v-if="black" style="position:fixed;inset:0;background:#000;z-index:999" />
</template>
