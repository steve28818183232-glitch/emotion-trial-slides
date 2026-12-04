<script setup lang="ts">
import { ref, watch, onUnmounted } from 'vue'
import { useSlideContext, useIsSlideActive } from '@slidev/client'
const props = defineProps<{ sec: number, at: number, label?: string }>()
const { $clicks } = useSlideContext()
const active = useIsSlideActive()
const left = ref(props.sec)
const state = ref<'idle' | 'run' | 'paused' | 'done'>('idle')
let id: any = null
const fmt = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
function beep() {
  try {
    const ac = new AudioContext(); const o = ac.createOscillator(); const g = ac.createGain()
    o.frequency.value = 880; g.gain.setValueAtTime(0.0001, ac.currentTime)
    g.gain.exponentialRampToValueAtTime(0.25, ac.currentTime + 0.02)
    g.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + 0.6)
    o.connect(g); g.connect(ac.destination); o.start(); o.stop(ac.currentTime + 0.65)
  } catch {}
}
function stop() { clearInterval(id); id = null }
function start() {
  if (id || left.value <= 0) return
  state.value = 'run'
  id = setInterval(() => { left.value--; if (left.value <= 0) { stop(); state.value = 'done'; beep() } }, 1000)
}
function reset() { stop(); left.value = props.sec; state.value = 'idle' }
function toggle() { if (id) { stop(); state.value = 'paused' } else start() }
/* 第 at 下點擊時開始；退回時重設 */
watch(() => $clicks.value >= props.at && active.value, (on) => { if (on) { reset(); start() } else reset() })
/* 本頁最後一個已出現的計時器才回應 T／R */
const el = ref<HTMLElement>()
function isTop() {
  const page = el.value?.closest('.slidev-page'); if (!page) return false
  const shown = [...page.querySelectorAll<HTMLElement>('.timer[data-at]')].map(x => +x.dataset.at!).filter(n => n <= $clicks.value)
  return shown.length > 0 && Math.max(...shown) === props.at
}
function onKey(e: KeyboardEvent) {
  if (!active.value || $clicks.value < props.at || !isTop()) return
  const k = e.key.toLowerCase()
  if (k === 't') toggle()
  else if (k === 'r') reset()
}
window.addEventListener('keydown', onKey)
onUnmounted(() => { stop(); window.removeEventListener('keydown', onKey) })
</script>
<template>
  <div ref="el" class="timer" :class="state" :data-at="at"><span v-if="label" class="lb">{{ label }}</span><span class="t">{{ fmt(left) }}</span></div>
</template>
