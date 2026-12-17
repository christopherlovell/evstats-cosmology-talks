<script setup>
// Rendered on every slide (Slidev global layer), unless the slide's
// frontmatter sets `footer: false`.
import { computed } from 'vue'
import { useNav } from '@slidev/client'
const nav = useNav()
const show = computed(() => nav.currentSlideRoute.value?.meta?.slide?.frontmatter?.footer !== false)
</script>

<template>
  <footer v-if="show" class="deck-footer">
    <span>Cosmology Talks</span>
    <span>arXiv:2610.23016</span>
    <span>{{ $slidev.nav.currentPage }} / {{ $slidev.nav.total }}</span>
  </footer>
</template>
