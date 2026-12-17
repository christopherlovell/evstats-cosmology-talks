<script setup>
// The forward / inverse modelling chain (tessera ModellingChain.vue, from
// East coast page 41), cut to three boxes for a square slide: Physics,
// Galaxies, Observations. Forward arrows above in blue, inverse below in
// green; highlighted arrows thicken and carry flowing dashes, the others dim.
//   forward / inverse: show those arrow groups
//   highlight: arrow ids, e.g. ['hmf', 'sed-fit']
//   compare: box id ('gal' or 'obs') marked as the point of comparison
import { computed, useId } from 'vue'

const props = defineProps({
  forward: { type: Boolean, default: true },
  inverse: { type: Boolean, default: true },
  highlight: { type: Array, default: () => [] },
  compare: { type: String, default: '' },
  compareLabel: { type: String, default: 'compare here' },
})

const BOXES = [
  { id: 'phys', x: 10, label: 'Physics', sub: 'cosmology, haloes' },
  { id: 'gal', x: 355, label: 'Galaxies', sub: 'physical properties' },
  { id: 'obs', x: 700, label: 'Observations', sub: 'observable properties' },
]
const BW = 290, BY = 195, BH = 170
const FORWARD = [
  { id: 'hmf', d: 'M140 185 V112 H470 V181', x: 305, y: 52, label: ['Halo models,', 'simulations'] },
  { id: 'sed', d: 'M530 185 V112 H860 V181', x: 695, y: 82, label: ['SED modelling'] },
]
const INVERSE = [
  { id: 'pheno', d: 'M470 375 V448 H140 V379', x: 305, y: 495, label: ['Phenomenological', 'modelling'] },
  { id: 'sed-fit', d: 'M860 375 V448 H530 V379', x: 695, y: 495, label: ['SED fitting'] },
]

// marker ids must be unique: Slidev keeps neighbouring slides in the DOM
const uid = 'mc3' + useId().replace(/[^\w-]/g, '-')
const on = computed(() => props.highlight.length > 0)
const cls = id => ({ hot: props.highlight.includes(id), dim: on.value && !props.highlight.includes(id) })
</script>

<template>
  <svg viewBox="0 0 1000 560" class="mchain" role="img"
       aria-label="physics, galaxies, observations: forward modelling arrows above, inverse modelling arrows below">
    <defs>
      <marker v-for="k in ['fwd', 'inv']" :id="`${uid}-head-${k}`" :key="'h' + k" viewBox="0 0 13 17"
              refX="3" refY="8.5" markerWidth="13" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto">
        <path d="M0 0 L13 8.5 L0 17 Z" :class="k" />
      </marker>
      <marker v-for="k in ['fwd', 'inv']" :id="`${uid}-bar-${k}`" :key="'b' + k" viewBox="-2 -13 4 26"
              refX="0" refY="0" markerWidth="4" markerHeight="26" markerUnits="userSpaceOnUse" orient="auto">
        <path d="M0 -13 V13" :class="['bar', k]" />
      </marker>
    </defs>

    <g v-for="b in BOXES" :key="b.id" :class="['bx', { cmp: compare === b.id }]">
      <rect :x="b.x" :y="BY" :width="BW" :height="BH" rx="28" class="box" />
      <text :x="b.x + BW / 2" :y="BY + 62" class="box-label">{{ b.label }}</text>
      <text :x="b.x + BW / 2" :y="BY + 102" class="sub">{{ b.sub }}</text>
      <text :x="b.x + BW / 2" :y="BY + 146" class="cmp-label">{{ compareLabel }}</text>
    </g>

    <g :class="['grp', { show: forward }]">
      <g v-for="a in FORWARD" :key="a.id" :class="['arrow', 'fwd', cls(a.id)]">
        <path :d="a.d" class="line" :marker-start="`url(#${uid}-bar-fwd)`" :marker-end="`url(#${uid}-head-fwd)`" />
        <text v-for="(l, i) in a.label" :key="i" :x="a.x" :y="a.y + 32 * i" class="lbl">{{ l }}</text>
      </g>
    </g>
    <g :class="['grp', { show: inverse }]">
      <g v-for="a in INVERSE" :key="a.id" :class="['arrow', 'inv', cls(a.id)]">
        <path :d="a.d" class="line" :marker-start="`url(#${uid}-bar-inv)`" :marker-end="`url(#${uid}-head-inv)`" />
        <text v-for="(l, i) in a.label" :key="i" :x="a.x" :y="a.y + 32 * i" class="lbl">{{ l }}</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.mchain { width: 100%; height: auto; display: block; overflow: visible; font-family: Arial, sans-serif; }
.box { fill: #dddddd; stroke: transparent; stroke-width: 6; transition: fill 0.5s ease, stroke 0.5s ease; }
.box-label { fill: #000; font-size: 37px; font-weight: 700; text-anchor: middle; }
.sub { fill: #222; font-size: 25px; text-anchor: middle; }
.cmp-label { fill: #c0102f; font-size: 27px; font-weight: 700; text-anchor: middle; opacity: 0; transition: opacity 0.5s ease; }
.bx.cmp .box { fill: #fbe9e5; stroke: #c0102f; }
.bx.cmp .cmp-label { opacity: 1; }
.fwd { --c: #799bc8; }
.inv { --c: #40b04c; }
marker path.fwd { fill: #799bc8; }
marker path.inv { fill: #40b04c; }
marker path.bar { fill: none; stroke-width: 4; }
marker path.bar.fwd { stroke: #799bc8; }
marker path.bar.inv { stroke: #40b04c; }
.line { fill: none; stroke: var(--c); stroke-width: 4; }
.lbl { fill: var(--c); font-size: 29px; font-weight: 700; text-anchor: middle; }
.grp { opacity: 0; transition: opacity 0.5s ease; }
.grp.show { opacity: 1; }
.arrow { transition: opacity 0.6s ease; }
.arrow.dim { opacity: 0.18; }
.arrow.hot .line { stroke-width: 7; stroke-dasharray: 18 12; animation: mc-flow 0.9s linear infinite; }
@keyframes mc-flow { to { stroke-dashoffset: -30; } }
</style>
