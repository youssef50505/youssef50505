import { test, expect } from '@playwright/test'

test('all 25 chapters are present and directly navigable', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await page.goto('./')
  await expect(page.locator('main > section')).toHaveCount(25)
  const menu = page.locator('#chapter-menu')
  await menu.locator('summary').click()
  const links = menu.getByRole('link')
  await expect(links).toHaveCount(25)
  const targets = await links.evaluateAll(nodes => nodes.map(node => node.getAttribute('href')!))
  for (let i = 0; i < targets.length; i++) {
    const id = 'chapter-' + String(i + 1).padStart(2, '0')
    expect(targets[i]).toBe('#' + id)
    await expect(page.locator('#' + id)).toHaveCount(1)
    if (i) await menu.locator('summary').click()
    await links.nth(i).click()
    await expect(page).toHaveURL(new RegExp('#' + id + '$'))
    await expect(menu).not.toHaveAttribute('open', '')
  }
  const arcade = await page.request.get(new URL('../', page.url()).href)
  expect(arcade.ok()).toBe(true)
  expect(await arcade.text()).toContain('Arcade')
})

test('each 3D study renders and its controls work', async ({ page }, info) => {
  const errors: string[] = []
  page.on('pageerror', error => errors.push(error.message))
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await page.goto('./')
  for (const model of ['ribbon', 'pharmacy', 'mars', 'learning', 'fiber']) {
    const scene = page.locator('[data-model="' + model + '"]')
    await scene.scrollIntoViewIfNeeded()
    await expect(scene).toHaveAttribute('data-ready', 'true', { timeout: 40_000 })
    await expect(scene).toHaveAttribute('data-renderer', /^(webgpu|webgl2)$/)
    const figure = scene.locator('..')
    await figure.getByRole('button', { name: 'Play' }).click()
    await expect(figure.getByRole('button', { name: 'Pause' })).toBeVisible()
    await figure.getByRole('button', { name: 'Pause' }).click()
    await scene.locator('.canvas-host').focus()
    await page.keyboard.press('ArrowRight')
    await figure.getByRole('button', { name: 'Reset view' }).click()
  }
  await page.goto('./#project/orbitx')
  await expect(page.locator('#chapter-04')).toBeInViewport()
  await page.goto('./')
  await page.screenshot({ path: info.outputPath('desktop-chapters.png') })
  expect(errors).toEqual([])
})

test('directory search, categories and all repository links work', async ({ page }) => {
  await page.goto('./#chapter-24')
  const search = page.getByRole('searchbox', { name: 'Search projects' })
  await search.fill('متن')
  await expect(page.locator('#result-count')).toHaveText('1 of 33 projects')
  await expect(page.locator('.directory-item:visible')).toHaveCount(1)
  await search.fill('unlisted-project')
  await expect(page.locator('#no-results')).toBeVisible()
  await search.fill('')
  await page.getByLabel('Category').selectOption('3D & AI')
  await expect(page.locator('.directory-item:visible')).toHaveCount(6)
  await page.getByLabel('Category').selectOption('')
  await expect(page.locator('.directory-item:visible')).toHaveCount(33)
  const urls = await page.locator('.directory-item h3 a').evaluateAll(nodes => nodes.map(n => n.getAttribute('href')))
  expect(new Set(urls).size).toBe(33)
  for (const url of urls) expect(url).toMatch(/^https:\/\/github\.com\/youssef50505\/[\w.-]+$/)
})

test('responsive layout and native navigation work at mobile widths', async ({ page }, info) => {
  await page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'dark' })
  await page.goto('./')
  for (const width of [360, 390, 768, 1440]) {
    await page.setViewportSize({ width, height: 850 })
    const dimensions = await page.evaluate(() => [document.documentElement.clientWidth, document.documentElement.scrollWidth])
    expect(dimensions[1]).toBeLessThanOrEqual(dimensions[0])
  }
  await page.setViewportSize({ width: 390, height: 850 })
  await page.locator('#chapter-menu summary').click()
  await page.getByRole('link', { name: /06 OptiCore/ }).click()
  await expect(page.locator('#chapter-06')).toBeInViewport()
  await page.goto('./')
  await page.screenshot({ path: info.outputPath('mobile-chapters.png') })
})

test('content and links remain available without JavaScript', async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false })
  const page = await context.newPage()
  await page.goto('http://127.0.0.1:4173/docs/studio/')
  await expect(page.locator('main > section')).toHaveCount(25)
  await expect(page.locator('.directory-item')).toHaveCount(33)
  await expect(page.locator('#chapter-03 .artwork img')).toBeVisible()
  await expect(page.getByRole('link', { name: 'Open the arcade ↗' })).toHaveAttribute('href', /github\.io/)
  await context.close()
})

test('every chapter illustration loads in both themes', async ({ page }) => {
  await page.goto('./')
  for (const colorScheme of ['light', 'dark'] as const) {
    await page.emulateMedia({ colorScheme, reducedMotion: 'reduce' })
    const images = await page.locator('main picture img').evaluateAll(async nodes => {
      return Promise.all(nodes.map(async node => {
        const image = node as HTMLImageElement
        image.loading = 'eager'
        try { await image.decode() } catch { return image.src }
        return image.naturalWidth ? '' : image.src
      }))
    })
    expect(images.length).toBeGreaterThanOrEqual(15)
    expect(images.filter(Boolean)).toEqual([])
  }
})

test('SVG fallback works without graphics support', async ({ page }) => {
  await page.addInitScript(() => {
    Object.defineProperty(navigator, 'gpu', { value: undefined, configurable: true })
    const original = HTMLCanvasElement.prototype.getContext
    HTMLCanvasElement.prototype.getContext = function (type: string, ...args: unknown[]) {
      if (type.includes('webgl') || type === 'webgpu') return null
      return Reflect.apply(original, this, [type, ...args])
    } as typeof original
  })
  await page.goto('./#chapter-06')
  const scene = page.locator('[data-model="fiber"]')
  await expect(scene).toHaveAttribute('data-renderer', 'svg', { timeout: 40_000 })
  await expect(scene.locator('img')).toBeVisible()
  await expect(page.locator('#chapter-06').getByRole('link', { name: 'Live demo ↗' })).toBeVisible()
})
