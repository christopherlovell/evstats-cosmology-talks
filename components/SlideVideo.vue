<script setup lang="ts">
// A video that plays from the start whenever its slide becomes active, and pauses on leaving.
import { onMounted, ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'

const props = defineProps<{ src: string, poster?: string }>()
const v = ref<HTMLVideoElement>()
const active = useIsSlideActive()
const url = (p?: string) => p && import.meta.env.BASE_URL + p.replace(/^\//, '')

function sync() {
  if (!v.value) return
  if (active.value) {
    v.value.currentTime = 0
    v.value.play().catch(() => {})
  }
  else {
    v.value.pause()
  }
}
watch(active, sync)
onMounted(sync)
</script>

<template>
  <video ref="v" :src="url(props.src)" :poster="url(props.poster)" muted playsinline preload="auto" class="fig" />
</template>
