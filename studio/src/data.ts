import projectsJson from '../../content/projects.json'
import type { ModelName } from './models'

export type Project = {
  slug: string
  title: string
  repo: string
  category: 'Platforms' | '3D & AI' | 'Tools & learning'
  summary: string
  stack: string[]
  featured?: boolean
  model?: Exclude<ModelName, 'ribbon'>
  liveUrl?: string
  status?: string
  story?: { problem: string; solution: string; decision: string }
}
export const projects = projectsJson as Project[]
export const featured = projects.filter(p => p.featured && p.model && p.story)
export const categories = ['Platforms', '3D & AI', 'Tools & learning'] as const
export const repoUrl = (project: Project) => 'https://github.com/youssef50505/' + project.repo
export const projectHash = (slug: string) => '#project/' + encodeURIComponent(slug)
export function projectFromHash(hash: string): Project | undefined {
  if (!hash.startsWith('#project/')) return undefined
  try { return featured.find(p => p.slug === decodeURIComponent(hash.slice(9))) }
  catch { return undefined }
}
export function normalizeSearch(value: string) {
  return value.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase()
    .replace(/[أإآٱ]/g, 'ا').replace(/ـ/g, '').trim()
}
export function filterProjects(query: string, category: string) {
  const needle = normalizeSearch(query)
  return projects.filter(p => (!category || p.category === category) &&
    (!needle || normalizeSearch([p.title, p.repo, p.summary, ...p.stack].join(' ')).includes(needle)))
}
