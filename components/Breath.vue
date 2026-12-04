<script setup lang="ts">
import { ref, watch, onUnmounted } from 'vue'
import { useSlideContext, useIsSlideActive } from '@slidev/client'
const props = withDefaults(defineProps<{ at: number, n?: number }>(), { n: 3 })
const { $clicks } = useSlideContext()
const active = useIsSlideActive()
const PH: [string, number, number][] = [['吸', 1500, 75], ['補吸', 800, 100], ['長～長～吐氣', 5000, 30]]
const size = ref(30); const dur = ref(300); const lbl = ref('準備'); const cnt = ref('')
let to: any[] = []
function stop() { to.forEach(clearTimeout); to = []; dur.value = 300; size.value = 30; lbl.value = '準備'; cnt.value = '' }
function start() {
  stop(); let t = 0
  for (const n of ['3', '2', '1']) { const tt = t; to.push(setTimeout(() => { lbl.value = n }, tt)); t += 1000 }
  for (let c = 0; c < props.n; c++) for (const p of PH) {
    const tt = t; to.push(setTimeout(() => { dur.value = p[1]; size.value = p[2]; lbl.value = p[0]; cnt.value = `第 ${c + 1} / ${props.n} 次` }, tt)); t += p[1]
  }
  to.push(setTimeout(() => { lbl.value = '完成 ✓'; cnt.value = '' }, t))
}
watch(() => $clicks.value >= props.at && active.value, on => on ? start() : stop())
function onKey(e: KeyboardEvent) { if (active.value && $clicks.value >= props.at && e.key.toLowerCase() === 't') start() }
window.addEventListener('keydown', onKey)
onUnmounted(() => { stop(); window.removeEventListener('keydown', onKey) })
</script>
<template>
  <div class="breath">
    <div class="ring" />
    <div class="ball" :style="{ width: size + '%', height: size + '%', transitionDuration: dur + 'ms' }" />
    <div class="lbl">{{ lbl }}</div><div class="cnt">{{ cnt }}</div>
  </div>
</template>
