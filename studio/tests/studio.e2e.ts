import { test, expect } from '@playwright/test'

test('3D scenes, project navigation, sharing and directory', async ({ page }, info) => {
  const errors: string[] = []
  page.on('pageerror', error => errors.push(error.message))
  page.on('console', message => { if (message.type() === 'error') errors.push(message.text()) })
  await page.goto('./')
  await expect(page).toHaveTitle(/Youssef Hassan/)
  const arcade = await page.request.get(new URL('../', page.url()).href)
  expect(arcade.ok()).toBe(true)
  expect(await arcade.text()).toContain('Arcade')
  await expect(page.getByRole('heading', { name: 'Software in motion.' })).toBeVisible()
  await expect(page.locator('#hero-scene')).toHaveAttribute('data-ready', 'true', { timeout: 40_000 })
  await expect(page.locator('#hero-scene')).toHaveAttribute('data-renderer', /^(webgpu|webgl2)$/)
  await page.screenshot({ path: info.outputPath('desktop-hero.png') })
  await page.getByRole('button', { name: 'Pause' }).first().click()
  await expect(page.getByRole('button', { name: 'Play' }).first()).toBeVisible()
  await page.getByRole('tab', { name: /ORBITX/ }).click()
  await expect(page.locator('.project-story').getByRole('heading', { name: 'ORBITX · Mars Sentinel', exact: true })).toBeVisible()
  await expect(page).toHaveURL(/#project\/orbitx$/)
  await expect(page.locator('#project-scene')).toHaveAttribute('data-ready', 'true', { timeout: 40_000 })
  await page.screenshot({ path: info.outputPath('desktop-project.png') })
  await page.getByRole('tab', { name: /ORBITX/ }).press('ArrowRight')
  await expect(page.getByRole('tab', { name: /Fahmak/ })).toHaveAttribute('aria-selected', 'true')
  await page.locator('#project-scene .canvas-host').focus()
  await page.keyboard.press('ArrowRight')
  await page.locator('.project-stage').getByRole('button', { name: 'Reset view' }).click()
  await page.getByRole('searchbox', { name: 'Search projects' }).fill('متن')
  await expect(page.locator('#directory-list')).toContainText('Matn')
  await expect(page.locator('#result-count')).toContainText('1 of')
  await page.getByRole('searchbox', { name: 'Search projects' }).fill('no-such-project')
  await expect(page.getByText('No projects match.')).toBeVisible()
  await page.getByRole('searchbox', { name: 'Search projects' }).fill('')
  await page.getByLabel('Category').selectOption('3D & AI')
  await expect(page.locator('#directory-list')).toContainText('OptiCore')
  expect(errors).toEqual([])
})

test('responsive layouts and a direct project link', async ({ page }, info) => {
  await page.goto('./#project/opticore')
  await expect(page.getByRole('tab', { name: /OptiCore/ })).toHaveAttribute('aria-selected', 'true')
  for (const width of [360, 390, 768, 1440]) {
    await page.setViewportSize({ width, height: 850 })
    await expect(page.locator('.project-story').getByRole('heading', { name: 'OptiCore 3D', exact: true })).toBeVisible()
    const dimensions = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth, content: document.documentElement.scrollWidth
    }))
    expect(dimensions.content).toBeLessThanOrEqual(dimensions.viewport)
  }
  await page.setViewportSize({ width: 390, height: 850 })
  await page.goto('./')
  await page.screenshot({ path: info.outputPath('mobile-hero.png') })
})

test('SVG fallback remains usable without graphics support', async ({ page }) => {
  await page.addInitScript(() => {
    Object.defineProperty(navigator, 'gpu', { value: undefined, configurable: true })
    const original = HTMLCanvasElement.prototype.getContext
    HTMLCanvasElement.prototype.getContext = function (type: string, ...args: unknown[]) {
      if (type.includes('webgl') || type === 'webgpu') return null
      return Reflect.apply(original, this, [type, ...args])
    } as typeof original
  })
  await page.goto('./')
  await expect(page.locator('#hero-scene')).toHaveAttribute('data-renderer', 'svg', { timeout: 40_000 })
  await expect(page.locator('#hero-poster')).toBeVisible()
  await page.getByRole('tab', { name: /OptiCore/ }).click()
  await expect(page.locator('.project-story').getByRole('heading', { name: 'OptiCore 3D', exact: true })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Live demo ↗' }).first()).toBeVisible()
})

test('reduced motion starts paused', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'dark' })
  await page.goto('./')
  await expect(page.locator('#hero-scene')).toHaveAttribute('data-ready', 'true', { timeout: 40_000 })
  await expect(page.locator('.hero-stage').getByRole('button', { name: 'Play' })).toBeVisible()
  await page.locator('.hero-stage').getByRole('button', { name: 'Play' }).click()
  await expect(page.locator('.hero-stage').getByRole('button', { name: 'Pause' })).toBeVisible()
})
