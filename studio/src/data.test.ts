import { describe, expect, it } from 'vitest'
import { categories, featured, filterProjects, normalizeSearch, projectFromHash, projectHash, projects, repoUrl } from './data'

describe('portfolio content', () => {
  it('has unique, linkable projects with supported categories', () => {
    expect(new Set(projects.map(p => p.slug)).size).toBe(projects.length)
    expect(new Set(projects.map(p => p.repo.toLowerCase())).size).toBe(projects.length)
    for (const p of projects) {
      expect(categories).toContain(p.category)
      expect(p.summary.length).toBeGreaterThan(8)
      expect(repoUrl(p)).toMatch(/^https:\/\/github\.com\/youssef50505\/[\w.-]+$/)
      if (p.liveUrl) expect(new URL(p.liveUrl).protocol).toBe('https:')
    }
  })
  it('provides a complete story and a distinct model for each featured project', () => {
    expect(featured.map(p => p.slug)).toEqual(['pharmacore', 'orbitx', 'fahmak', 'opticore'])
    expect(new Set(featured.map(p => p.model)).size).toBe(4)
    for (const p of featured) expect(Object.values(p.story!)).toHaveLength(3)
  })
  it('resolves share links and ignores malformed fragments', () => {
    for (const p of featured) expect(projectFromHash(projectHash(p.slug))).toBe(p)
    expect(projectFromHash('#project/%E0%A4%A')).toBeUndefined()
    expect(projectFromHash('#work')).toBeUndefined()
    expect(projectFromHash('#project/missing')).toBeUndefined()
  })
  it('filters by category, technology and normalized Arabic', () => {
    expect(filterProjects('PostgreSQL', 'Platforms').some(p => p.slug === 'pharmacore')).toBe(true)
    expect(filterProjects('متن', '').map(p => p.slug)).toContain('matn')
    expect(normalizeSearch('  أَحمدـ ')).toBe('احمد')
    expect(filterProjects('unlisted-project', '')).toHaveLength(0)
    expect(filterProjects('', '')).toHaveLength(projects.length)
  })
})
