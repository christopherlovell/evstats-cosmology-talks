<script setup lang="ts">
// A video that plays from the start whenever its slide becomes active, and pauses on leaving.
// When printing (PDF export) it shows the still `print` instead, or the poster.
import { onMounted, ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'

const props = defineProps<{ src: string, poster?: string, print?: string }>()
const v = ref<HTMLVideoElement>()
const active = useIsSlideActive()
const { isPrintMode } = useNav()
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
  <img v-if="isPrintMode" :src="url(props.print ?? props.poster)" class="fig" alt="">
  <video v-else ref="v" :src="url(props.src)" :poster="url(props.poster)" muted playsinline preload="auto" class="fig" />
</template>
