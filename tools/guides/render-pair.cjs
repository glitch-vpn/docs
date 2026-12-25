// Offline export. Use the local Playwright installation and a pipe to Chrome.
const {chromium} = require(process.env.GUIDE_PLAYWRIGHT || 'playwright')
const fs = require('node:fs')
const path = require('node:path')

async function render(folder) {
  const cfg = JSON.parse(fs.readFileSync(path.join(folder,'pair.json'),'utf8'))
  const browser = await chromium.launch({channel:'chrome', args:['--disable-background-networking']})
  try {
    const page = await browser.newPage()
    await page.route('**/*',route=>{
      const name = route.request().url().slice('https://render.invalid/'.length)
      if (!/^(?:render\.html|[ths]\d+\.jpg)$/.test(name)) return route.abort()
      return route.fulfill({path:path.join(folder,name)})
    })
    await page.goto('https://render.invalid/render.html')
    await page.addScriptTag({path:path.join(__dirname,'pair.js')})
    if (cfg.demo) await page.addScriptTag({path:path.join(__dirname,'pair-preview.js')})
    for (const theme of ['dark','light']) {
      const bytes = await page.evaluate(args=>encodePair(...args),[cfg,theme==='light'])
      fs.writeFileSync(path.join(folder,theme+'.h264'), Buffer.from(bytes,'base64'))
    }
  } finally {
    await browser.close()
  }
}
render(process.argv[2]).catch(error=>{console.error(error);process.exitCode=1})
