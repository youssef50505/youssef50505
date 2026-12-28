import './style.css'
import { filterProjects, projects } from './data'
import type { ModelName } from './models'
import type { SceneViewer } from './viewer'

const menu = document.querySelector<HTMLDetailsElement>('#chapter-menu')!
menu.addEventListener('click', event => {
  if ((event.target as Element).closest('a')) menu.open = false
})
document.addEventListener('click', event => {
  if (!menu.contains(event.target as Node)) menu.open = false
})
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open) {
    menu.open = false
    menu.querySelector('summary')?.focus()
  }
})

const search = document.querySelector<HTMLInputElement>('#search')!
const category = document.querySelector<HTMLSelectElement>('#category')!
const rows = [...document.querySelectorAll<HTMLElement>('[data-project]')]
const count = document.querySelector<HTMLElement>('#result-count')!
const empty = document.querySelector<HTMLElement>('#no-results')!
function filter() {
  const matches = new Set(filterProjects(search.value, category.value).map(p => p.slug))
  for (const row of rows) row.hidden = !matches.has(row.dataset.project!)
  count.textContent = matches.size + ' of ' + projects.length + ' projects'
  empty.hidden = matches.size !== 0
}
search.disabled = category.disabled = false
search.addEventListener('input', filter)
category.addEventListener('change', filter)
filter()

function mountScene(scene: HTMLElement, Viewer: typeof import('./viewer').SceneViewer) {
  const figure = scene.closest('figure')!
  const play = figure.querySelector<HTMLButtonElement>('[data-action="play"]')!
  const reset = figure.querySelector<HTMLButtonElement>('[data-action="reset"]')!
  let viewer: SceneViewer | undefined
  const update = (playing: boolean, available: boolean) => {
    play.disabled = reset.disabled = !available
    play.textContent = available ? (playing ? 'Pause' : 'Play') : 'Static preview'
    play.setAttribute('aria-pressed', String(available && playing))
  }
  viewer = new Viewer(scene, scene.dataset.model as ModelName, update)
  play.addEventListener('click', () => viewer?.setPlaying(play.textContent === 'Play'))
  reset.addEventListener('click', () => viewer?.reset())
}

// Content and navigation are usable before the graphics bundle loads.
if ('IntersectionObserver' in window) {
  const scenes = [...document.querySelectorAll<HTMLElement>('[data-model]')]
  let renderer: Promise<typeof import('./viewer')> | undefined
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue
      const scene = entry.target as HTMLElement
      observer.unobserve(scene)
      renderer ??= import('./viewer')
      void renderer.then(({ SceneViewer }) => mountScene(scene, SceneViewer)).catch(() => {
        scene.dataset.renderer = 'svg'
      })
    }
  }, { rootMargin: '200px' })
  scenes.forEach(scene => observer.observe(scene))
}
