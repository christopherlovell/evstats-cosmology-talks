<script setup lang="ts">
// Cartoon of a dark matter halo accreting gas along filaments onto its central galaxy.
const C = { x: 128, y: 88 }
const filaments = [
  'M 6 18 C 50 30, 85 55, 128 88',
  'M 236 30 C 200 52, 165 66, 128 88',
  'M 150 172 C 145 140, 136 115, 128 88',
]
// the same streams, stopping short of the galaxy so the arrowheads stay visible
const streams = [
  'M 14 22 C 52 33, 82 54, 110 74',
  'M 228 35 C 198 54, 168 67, 148 79',
  'M 149 164 C 145 138, 138 120, 132 107',
]
</script>

<template>
  <svg viewBox="0 0 240 175" class="halo-acc" role="img" aria-label="cartoon of gas accreting along filaments onto a galaxy at the centre of a dark matter halo">
    <defs>
      <radialGradient id="ha-halo">
        <stop offset="0" stop-color="#7a6aa8" stop-opacity="0.55" />
        <stop offset="0.6" stop-color="#7a6aa8" stop-opacity="0.25" />
        <stop offset="1" stop-color="#7a6aa8" stop-opacity="0" />
      </radialGradient>
      <radialGradient id="ha-gal">
        <stop offset="0" stop-color="#fffbe8" />
        <stop offset="0.45" stop-color="#f6c85f" />
        <stop offset="1" stop-color="#e07b39" stop-opacity="0" />
      </radialGradient>
      <marker id="ha-arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="#2f6db5" />
      </marker>
    </defs>

    <!-- cosmic web filaments -->
    <path v-for="(d, i) in filaments" :key="'f' + i" :d="d" class="fil" />

    <!-- dark matter halo -->
    <circle :cx="C.x" :cy="C.y" r="62" fill="url(#ha-halo)" />
    <circle :cx="C.x" :cy="C.y" r="50" class="rvir" />

    <!-- gas inflow along each filament -->
    <path v-for="(d, i) in streams" :key="'g' + i" :d="d" class="gas" marker-end="url(#ha-arrow)" />

    <!-- central galaxy -->
    <ellipse :cx="C.x" :cy="C.y" rx="17" ry="8" :transform="`rotate(-25 ${C.x} ${C.y})`" fill="url(#ha-gal)" />
    <circle :cx="C.x" :cy="C.y" r="2.6" fill="#fffbe8" />

    <!-- labels -->
    <text x="178" y="124" class="lab">dark matter</text>
    <text x="178" y="136" class="lab">halo</text>
    <line x1="176" y1="122" x2="164" y2="113" class="lead" />
    <text x="96" y="122" class="lab" text-anchor="end">galaxy</text>
    <line x1="98" y1="118" x2="118" y2="94" class="lead" />
    <text x="40" y="62" class="lab gaslab" text-anchor="middle">gas inflow</text>
    <text x="40" y="76" class="lab gaslab" text-anchor="middle"><tspan class="it">f</tspan><tspan class="sub" dy="3">b</tspan><tspan class="it" dy="-3"> Ṁ</tspan><tspan class="sub" dy="3">h</tspan></text>
  </svg>
</template>

<style scoped>
.halo-acc { width: 100%; height: auto; overflow: visible; }
.fil { fill: none; stroke: #c9d3e4; stroke-width: 13; stroke-linecap: round; opacity: 0.75; }
.rvir { fill: none; stroke: #7a6aa8; stroke-width: 0.8; stroke-dasharray: 3 3; opacity: 0.7; }
.gas {
  fill: none; stroke: #2f6db5; stroke-width: 2; stroke-linecap: round;
  stroke-dasharray: 6 6; animation: ha-flow 2.4s linear infinite;
}
@keyframes ha-flow { to { stroke-dashoffset: -24; } }
.lab { font-family: Arial, sans-serif; font-size: 11px; fill: #444; }
.gaslab { fill: #2f6db5; font-weight: 600; }
.it { font-style: italic; }
.sub { font-size: 8px; }
.lead { stroke: #888; stroke-width: 0.7; }
</style>
