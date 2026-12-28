import './style.css'
import { categories, featured, filterProjects, projectFromHash, projectHash, repoUrl, type Project } from './data'
import type { ModelName } from './models'
import type { SceneViewer } from './viewer'
import ribbonLight from '../../assets/motion/ribbon-light.svg?url'
import ribbonDark from '../../assets/motion/ribbon-dark.svg?url'
import pharmacyLight from '../../assets/motion/pharmacore-light.svg?url'
import pharmacyDark from '../../assets/motion/pharmacore-dark.svg?url'
import marsLight from '../../assets/motion/orbitx-light.svg?url'
import marsDark from '../../assets/motion/orbitx-dark.svg?url'
import learningLight from '../../assets/motion/fahmak-light.svg?url'
import learningDark from '../../assets/motion/fahmak-dark.svg?url'
import fiberLight from '../../assets/motion/opticore-light.svg?url'
import fiberDark from '../../assets/motion/opticore-dark.svg?url'

const posters: Record<ModelName, [string, string]> = {
  ribbon: [ribbonLight, ribbonDark], pharmacy: [pharmacyLight, pharmacyDark],
  mars: [marsLight, marsDark], learning: [learningLight, learningDark], fiber: [fiberLight, fiberDark]
}
const $ = <T extends HTMLElement>(selector: string) => document.querySelector<T>(selector)!
const heroScene = $('#hero-scene'), projectScene = $('#project-scene')
const tabs = $('.project-tabs'), story = $('.project-story')
const search = $<HTMLInputElement>('#search'), category = $<HTMLSelectElement>('#category')
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)')
let selected = projectFromHash(location.hash) ?? featured[0]
let projectViewer: SceneViewer | undefined

function setPoster(kind: 'hero' | 'project', model: ModelName) {
  $<HTMLImageElement>('#' + kind + '-poster').src = posters[model][0]
  $<HTMLSourceElement>('#' + kind + '-dark').srcset = posters[model][1]
}
setPoster('hero', 'ribbon')

function text<K extends keyof HTMLElementTagNameMap>(tag: K, value: string, className?: string) {
  const el = document.createElement(tag)
  el.textContent = value
  if (className) el.className = className
  return el
}
function link(label: string, href: string) {
  const a = text('a', label)
  a.href = href
  return a
}
function renderStory(project: Project) {
  story.replaceChildren(text('h3', project.title), text('p', project.summary, 'summary'))
  const notes = document.createElement('dl')
  notes.className = 'story-notes'
  for (const [label, value] of [
    ['The problem', project.story!.problem], ['The solution', project.story!.solution],
    ['Engineering decision', project.story!.decision]
  ]) {
    const row = document.createElement('div')
    row.append(text('dt', label), text('dd', value))
    notes.append(row)
  }
  const links = document.createElement('div')
  links.className = 'story-links'
  links.append(link('Repository ↗', repoUrl(project)))
  if (project.liveUrl) links.append(link('Live demo ↗', project.liveUrl))
  story.append(notes, text('p', project.stack.join(' · '), 'stack'), links)
  if (!reducedMotion.matches && 'animate' in story) {
    story.getAnimations().forEach(a => a.cancel())
    story.animate([{ opacity: .35, transform: 'translateY(5px)' }, { opacity: 1, transform: 'none' }],
      { duration: 220, easing: 'ease-out' })
  }
}
function selectProject(project: Project, updateUrl: boolean) {
  selected = project
  for (const button of tabs.querySelectorAll<HTMLButtonElement>('button')) {
    const active = button.dataset.slug === project.slug
    button.setAttribute('aria-selected', String(active))
    button.tabIndex = active ? 0 : -1
  }
  $('#project-panel').setAttribute('aria-labelledby', 'tab-' + project.slug)
  $('#model-caption').textContent = project.title + ' / sculpture'
  $<HTMLImageElement>('#project-poster').alt = project.title + ' sculpture'
  setPoster('project', project.model!)
  renderStory(project)
  projectViewer?.select(project.model!)
  if (updateUrl && location.hash !== projectHash(project.slug)) history.pushState(null, '', projectHash(project.slug))
}
featured.forEach((project, index) => {
  const button = document.createElement('button')
  button.type = 'button'
  button.id = 'tab-' + project.slug
  button.dataset.slug = project.slug
  button.setAttribute('role', 'tab')
  button.setAttribute('aria-controls', 'project-panel')
  button.append(text('span', String(index + 1).padStart(2, '0'), 'tab-number'), project.title)
  button.addEventListener('click', () => selectProject(project, true))
  button.addEventListener('keydown', event => {
    const moves: Record<string, number> = {
      ArrowRight: (index + 1) % featured.length, ArrowLeft: (index + featured.length - 1) % featured.length,
      Home: 0, End: featured.length - 1
    }
    if (!(event.key in moves)) return
    event.preventDefault()
    const next = featured[moves[event.key]]
    selectProject(next, true)
    $('#tab-' + next.slug).focus()
  })
  tabs.append(button)
})
selectProject(selected, false)
function syncHash() {
  const project = projectFromHash(location.hash)
  if (project && project !== selected) selectProject(project, false)
  if (project) $('#work').scrollIntoView({ behavior: 'instant' })
}
window.addEventListener('hashchange', syncHash)
window.addEventListener('popstate', syncHash)
if (projectFromHash(location.hash)) requestAnimationFrame(syncHash)

function renderDirectory() {
  const matches = filterProjects(search.value, category.value)
  $('#result-count').textContent = matches.length + ' of ' + filterProjects('', '').length + ' projects'
  const list = $('#directory-list')
  list.replaceChildren()
  if (!matches.length) {
    list.append(text('p', 'No projects match. Try another name or category.'))
    return
  }
  for (const project of matches) {
    const item = document.createElement('article')
    item.className = 'directory-item'
    const title = document.createElement('h3')
    title.append(link(project.title + ' ↗', repoUrl(project)))
    item.append(text('p', project.category + (project.status ? ' · ' + project.status : ''), 'category'),
      title, text('p', project.summary))
    if (project.stack.length) item.append(text('p', project.stack.join(' · '), 'stack'))
    if (project.liveUrl) item.append(link('Live demo ↗', project.liveUrl))
    list.append(item)
  }
}
for (const name of categories) category.add(new Option(name, name))
search.addEventListener('input', renderDirectory)
category.addEventListener('change', renderDirectory)
renderDirectory()

function bindControls(scene: HTMLElement) {
  const figure = scene.closest('figure')!
  const play = figure.querySelector<HTMLButtonElement>('[data-action="play"]')!
  const reset = figure.querySelector<HTMLButtonElement>('[data-action="reset"]')!
  let viewer: SceneViewer | undefined
  const update = (playing: boolean, available: boolean) => {
    play.disabled = reset.disabled = !available
    play.textContent = available ? (playing ? 'Pause' : 'Play') : 'Static preview'
    play.setAttribute('aria-pressed', String(available && playing))
  }
  update(!reducedMotion.matches, false)
  play.addEventListener('click', () => {
    if (viewer) viewer.setPlaying(play.textContent === 'Play')
  })
  reset.addEventListener('click', () => viewer?.reset())
  return { update, attach: (v: SceneViewer) => { viewer = v } }
}
const heroControls = bindControls(heroScene), projectControls = bindControls(projectScene)
// Load the renderer after the readable content and SVG fallbacks are available.
import('./viewer').then(({ SceneViewer }) => {
  const hero = new SceneViewer(heroScene, 'ribbon', heroControls.update)
  const work = new SceneViewer(projectScene, selected.model!, projectControls.update)
  heroControls.attach(hero)
  projectControls.attach(work)
  projectViewer = work
}).catch(() => {
  heroScene.dataset.renderer = projectScene.dataset.renderer = 'svg'
})
