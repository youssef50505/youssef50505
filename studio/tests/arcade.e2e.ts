import { test, expect } from '@playwright/test'

test('arcade deep links, tic-tac-toe wins and restart', async ({ page }) => {
  await page.goto('../#tic-tac-toe')
  await expect(page.getByRole('heading', { name: 'Tic-tac-toe' })).toBeVisible()
  for (const square of [1, 4, 2, 5, 3]) await page.getByRole('button', { name: 'Square ' + square, exact: true }).click()
  await expect(page.locator('#status')).toHaveText('X wins!')
  await page.getByRole('button', { name: 'Restart' }).click()
  await expect(page.locator('#status')).toHaveText('X to play')
  await page.getByRole('button', { name: 'Memory', exact: true }).click()
  await expect(page).toHaveURL(/#memory$/)
  await page.goBack()
  await expect(page.getByRole('heading', { name: 'Tic-tac-toe' })).toBeVisible()
})

test('memory matches all pairs and reaction handles early and valid presses', async ({ page }) => {
  await page.addInitScript(() => { Math.random = () => .5 })
  await page.goto('../#memory')
  const values = ['◆','●','▲','★','✦','■','◆','●','▲','★','✦','■']
  for (let i = values.length - 1; i > 0; i--) {
    const j = Math.floor(.5 * (i + 1))
    ;[values[i], values[j]] = [values[j], values[i]]
  }
  for (const symbol of ['◆','●','▲','★','✦','■']) {
    for (const index of values.flatMap((v, i) => v === symbol ? [i] : [])) {
      await page.getByRole('button', { name: 'Hidden card ' + (index + 1), exact: true }).click()
    }
  }
  await expect(page.locator('#status')).toHaveText('Complete in 6 moves!')
  await page.getByRole('button', { name: 'Reaction', exact: true }).click()
  await page.getByRole('button', { name: 'Start', exact: true }).click()
  await page.getByRole('button', { name: 'Wait…' }).click()
  await expect(page.locator('#status')).toHaveText('Too early.')
  await page.getByRole('button', { name: 'Try again' }).click()
  await page.getByRole('button', { name: 'Now!' }).click()
  await expect(page.locator('#status')).toHaveText(/\d+ ms/)
})
