// PDF with a page per click. slidev's --per-slide ignores --with-clicks, and the
// whole-deck print page stops after slide 9, so visit each slide and click here.
// Run from the deck folder:
//   node tools/export_clicks.mjs [output.pdf] [slide:click,click ...]
// where e.g. 4:0,3,15 keeps only those clicks of slide 4 (default: all)
import { execFileSync, spawn } from 'node:child_process'
import fs from 'node:fs/promises'
import { chromium } from 'playwright-chromium'
import { PDFDocument } from 'pdf-lib'

const [out = 'evs_cosmology_talks.pdf', ...picks] = process.argv.slice(2)
const keep = Object.fromEntries(picks.map(p => {
  const [no, ks] = p.split(':')
  return [no, ks.split(',').map(Number)]
}))
const port = 3948, size = { width: 760, height: 760 }
const server = spawn('npx', ['slidev', 'slides.md', '--port', port, '--open', 'false'],
  { stdio: ['pipe', 'ignore', 'inherit'], detached: true })
const url = (no, k) => `http://localhost:${port}/${no}?print=clicks&clicks=${k}`

try {
  for (let i = 0; ; i++) {
    if (await fetch(`http://localhost:${port}/`).then(r => r.ok, () => false)) break
    if (i > 60) throw new Error('the dev server did not start')
    await new Promise(r => setTimeout(r, 1000))
  }
  const browser = await chromium.launch({ executablePath: '/snap/bin/chromium' })
  const page = await browser.newPage({ viewport: size })
  const pdf = await PDFDocument.create()

  // the slide and click counts, from the presenter's own state
  await page.goto(`http://localhost:${port}/1`)
  await page.waitForFunction(() => window.__slidev__?.nav)
  const total = await page.evaluate(() => window.__slidev__.nav.total)

  for (let no = 1; no <= total; no++) {
    await page.goto(`http://localhost:${port}/${no}`)
    await page.waitForFunction(n => window.__slidev__?.nav?.currentPage === n, no)
    await page.waitForTimeout(1500)
    const clicks = await page.evaluate(() => window.__slidev__.nav.clicksTotal)
    const steps = keep[no] ?? Array.from({ length: clicks + 1 }, (_, k) => k)
    for (const k of steps) {
      await page.goto(url(no, k))
      await page.emulateMedia({ colorScheme: 'light', media: 'screen' })
      await page.locator(`[data-slidev-no="${no}"]`).first().waitFor()
      await page.waitForTimeout(2500)
      const one = await PDFDocument.load(await page.pdf({ ...size, pageRanges: '1', printBackground: true, preferCSSPageSize: true }))
      pdf.addPage((await pdf.copyPages(one, [0]))[0])
    }
    console.log(`slide ${no}: clicks ${steps.join(' ')}`)
  }
  // each page brings its own copy of the images: merge them (160 -> 35 MB)
  await fs.writeFile(`${out}.tmp`, await pdf.save())
  execFileSync('mutool', ['clean', '-gggg', '-z', `${out}.tmp`, out])
  await fs.rm(`${out}.tmp`)
  console.log(`${out}: ${pdf.getPageCount()} pages`)
  await browser.close()
} finally {
  process.kill(-server.pid)
}
