<script setup>
// Extreme value statistics of a steep, mass-function-like distribution.
// Top: the parent distribution (log y), with the median of the maximum for
// each N marked on it. Bottom: the PDF of the largest of N draws,
// N f F^(N-1), one more N per step.
import { computed } from 'vue'

const props = defineProps({ step: { type: Number, default: 0 } })

const NS = [10, 1e3, 1e5, 1e7]
const NLAB = ['10', '10³', '10⁵', '10⁷']
const COL = ['#9ecae1', '#6baed6', '#2f7fc1', '#08306b']

const W = 1000, L = 70, R = 20
const TOP = { y0: 20, h: 245 }, BOT = { y0: 325, h: 230 }
const H = BOT.y0 + BOT.h + 70
const X0 = 9, X1 = 15.6, n = 500
const xs = Array.from({ length: n }, (_, i) => X0 + ((X1 - X0) * i) / (n - 1))
const dx = xs[1] - xs[0]

// dn/dlog M ~ M^-0.9 exp[-(M / 10^13)^0.7], normalised to unit area
const raw = xs.map(x => 10 ** (-0.9 * (x - X0)) * Math.exp(-(10 ** (0.7 * (x - 13)))))
const tot = raw.reduce((a, b) => a + b, 0) * dx
const f = raw.map(v => v / tot)
// survival function from the top, so 1 - F keeps its precision in the tail
const S = new Array(n).fill(0)
for (let i = n - 2; i >= 0; i--) S[i] = S[i + 1] + f[i + 1] * dx

const pdfs = NS.map(N => xs.map((_, i) => N * f[i] * Math.exp((N - 1) * Math.log1p(-S[i]))))
const medians = NS.map(N => xs[S.findIndex(s => Math.exp(N * Math.log1p(-s)) >= 0.5)])

const px = x => L + ((W - L - R) * (x - X0)) / (X1 - X0)
const LOGMIN = -12
const pyTop = v => TOP.y0 + (TOP.h * (Math.log10(f[0]) - Math.max(Math.log10(v), LOGMIN))) / (Math.log10(f[0]) - LOGMIN)
const PMAX = Math.max(...pdfs[NS.length - 1])
const pyBot = v => BOT.y0 + BOT.h - (BOT.h * v) / (1.08 * PMAX)

const path = (ys, py) => ys.map((v, i) => `${i ? 'L' : 'M'}${px(xs[i]).toFixed(1)} ${py(v).toFixed(1)}`).join(' ')
const parent = path(f, pyTop)
const parentFill = `${parent} L${px(X1)} ${TOP.y0 + TOP.h} L${px(X0)} ${TOP.y0 + TOP.h} Z`
const curves = pdfs.map(p => path(p, pyBot))
const ticks = [9, 10, 11, 12, 13, 14, 15]
const shown = computed(() => NS.map((_, k) => k <= props.step))
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" class="evs" role="img"
       aria-label="parent distribution and the distribution of its maximum for N = 10 to 10 million draws">
    <!-- parent distribution -->
    <path :d="parentFill" class="parent-fill" />
    <path :d="parent" class="parent" />
    <text :x="L + 14" :y="TOP.y0 + TOP.h - 16" class="lab on-fill">parent f(m), log scale</text>
    <g v-for="(m, k) in medians" :key="'m' + k" :class="['fade', { on: shown[k] }]">
      <line :x1="px(m)" :x2="px(m)" :y1="pyTop(f[xs.indexOf(m)]) - 4" :y2="BOT.y0 + BOT.h" class="guide" :style="{ stroke: COL[k] }" />
      <circle :cx="px(m)" :cy="pyTop(f[xs.indexOf(m)])" r="7" :style="{ fill: COL[k] }" />
    </g>
    <line :x1="L" :x2="W - R" :y1="TOP.y0 + TOP.h" :y2="TOP.y0 + TOP.h" class="axis" />
    <!-- the parent is the halo mass function, which theory predicts well -->
    <g class="hmf-box">
      <rect :x="W - R - 345" :y="TOP.y0 + 4" width="340" height="78" rx="12" />
      <text :x="W - R - 175" :y="TOP.y0 + 37" class="hb1">Halo mass function</text>
      <text :x="W - R - 175" :y="TOP.y0 + 68" class="hb2">predicted accurately by theory</text>
    </g>

    <!-- PDF of the maximum -->
    <g v-for="(d, k) in curves" :key="'c' + k" :class="['fade', { on: shown[k] }]">
      <path :d="d" class="curve" :style="{ stroke: COL[k] }" />
      <text :x="px(medians[k]) + (k === 2 ? -12 : 10)" :y="pyBot(Math.max(...pdfs[k])) - 8" class="nlab"
            :text-anchor="k === 2 ? 'end' : 'start'" :style="{ fill: COL[k] }">N = {{ NLAB[k] }}</text>
    </g>
    <text :x="L + 14" :y="BOT.y0 + 22" class="lab">PDF of the largest of N draws</text>
    <line :x1="L" :x2="W - R" :y1="BOT.y0 + BOT.h" :y2="BOT.y0 + BOT.h" class="axis" />
    <g v-for="t in ticks" :key="'t' + t">
      <line :x1="px(t)" :x2="px(t)" :y1="BOT.y0 + BOT.h" :y2="BOT.y0 + BOT.h - 8" class="axis" />
      <text :x="px(t)" :y="BOT.y0 + BOT.h + 30" class="tick">{{ t }}</text>
    </g>
    <text :x="(L + W - R) / 2" :y="BOT.y0 + BOT.h + 58" class="xlab">log₁₀ mass</text>
  </svg>
</template>

<style scoped>
.evs { width: 100%; height: auto; display: block; font-family: Arial, sans-serif; overflow: visible; }
.parent { fill: none; stroke: #777; stroke-width: 3; }
.parent-fill { fill: #eee; }
.axis { stroke: #555; stroke-width: 2; }
.guide { stroke-width: 1.6; stroke-dasharray: 6 6; opacity: 0.7; }
.curve { fill: none; stroke-width: 4.5; }
.lab { font-size: 26px; fill: #666; paint-order: stroke; stroke: #fff; stroke-width: 10px; }
.nlab { font-size: 28px; font-weight: 700; paint-order: stroke; stroke: #fff; stroke-width: 8px; }
.tick { font-size: 26px; fill: #444; text-anchor: middle; }
.xlab { font-size: 28px; fill: #444; text-anchor: middle; }
.lab.on-fill { stroke: #eee; }
.hmf-box rect { fill: #ddefdb; }
.hmf-box text { text-anchor: middle; fill: #2f5d34; }
.hb1 { font-size: 27px; font-weight: 700; }
.hb2 { font-size: 24px; }
.fade { opacity: 0; transition: opacity 0.6s ease; }
.fade.on { opacity: 1; }
</style>
