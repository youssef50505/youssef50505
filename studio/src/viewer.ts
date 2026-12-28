import {
  AmbientLight, DirectionalLight, Group, HemisphereLight, PerspectiveCamera, Scene,
  SRGBColorSpace, WebGPURenderer
} from 'three/webgpu'
import { createModel, disposeModel, type ModelName } from './models'

/** A progressive 3D enhancement. The SVG poster remains visible until a frame renders. */
export class SceneViewer {
  private readonly scene = new Scene()
  private readonly camera = new PerspectiveCamera(36, 1, .1, 100)
  private readonly pivot = new Group()
  private model: Group
  private renderer?: WebGPURenderer
  private frame = 0
  private lastTime = 0
  private elapsed = 0
  private visible = false
  private initializing = false
  private failed = false
  private dirty = true
  private playing = true
  private pitch = .19
  private yaw = -.28
  private pointer?: { id: number; x: number; y: number }
  private readonly motion = matchMedia('(prefers-reduced-motion: reduce)')
  private readonly resize: ResizeObserver
  private readonly intersection: IntersectionObserver
  private readonly host: HTMLElement

  constructor(private readonly element: HTMLElement, private name: ModelName,
    private readonly notify: (playing: boolean, available: boolean) => void) {
    this.host = element.querySelector<HTMLElement>('.canvas-host')!
    this.model = createModel(name)
    this.pivot.add(this.model)
    this.scene.add(this.pivot)
    this.scene.add(new AmbientLight(0xfff2de, 1.35))
    this.scene.add(new HemisphereLight(0xfff5e8, 0x616d96, 1.7))
    const key = new DirectionalLight(0xffe4c6, 3.2)
    key.position.set(-3, 5, 5)
    this.scene.add(key)
    const rim = new DirectionalLight(0x9caeff, 2.2)
    rim.position.set(3, 1, -3)
    this.scene.add(rim)
    this.camera.position.set(0, 0, 8)
    this.playing = !this.motion.matches
    this.notify(this.playing, false)
    this.resize = new ResizeObserver(() => this.fit())
    this.resize.observe(element)
    this.intersection = new IntersectionObserver(entries => {
      this.visible = entries[0].isIntersecting
      if (this.visible) {
        void this.initialize()
        this.schedule()
      } else {
        cancelAnimationFrame(this.frame)
        this.frame = 0
        this.lastTime = 0
      }
    }, { rootMargin: '120px' })
    this.intersection.observe(element)
    this.motion.addEventListener('change', event => this.setPlaying(!event.matches))
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) {
        cancelAnimationFrame(this.frame)
        this.frame = 0
        this.lastTime = 0
      } else this.schedule()
    })
    window.addEventListener('pagehide', event => {
      if (event.persisted) return
      cancelAnimationFrame(this.frame)
      this.resize.disconnect()
      this.intersection.disconnect()
      disposeModel(this.model)
      if (this.renderer) void this.renderer.dispose().catch(() => {})
    })
    this.host.addEventListener('pointerdown', event => {
      if (event.button !== 0) return
      this.pointer = { id: event.pointerId, x: event.clientX, y: event.clientY }
      this.host.setPointerCapture(event.pointerId)
      this.setPlaying(false)
    })
    this.host.addEventListener('pointermove', event => {
      if (!this.pointer || this.pointer.id !== event.pointerId) return
      this.yaw += (event.clientX - this.pointer.x) * .012
      this.pitch = Math.max(-1.2, Math.min(1.2, this.pitch + (event.clientY - this.pointer.y) * .009))
      this.pointer = { id: event.pointerId, x: event.clientX, y: event.clientY }
      this.invalidate()
    })
    const release = () => { this.pointer = undefined }
    this.host.addEventListener('pointerup', release)
    this.host.addEventListener('pointercancel', release)
    this.host.addEventListener('lostpointercapture', release)
    this.host.addEventListener('keydown', event => {
      const moves: Record<string, [number, number]> = {
        ArrowLeft: [-.15, 0], ArrowRight: [.15, 0], ArrowUp: [0, -.12], ArrowDown: [0, .12]
      }
      if (!(event.key in moves)) return
      event.preventDefault()
      const [x, y] = moves[event.key]
      this.yaw += x
      this.pitch = Math.max(-1.2, Math.min(1.2, this.pitch + y))
      this.setPlaying(false)
      this.invalidate()
    })
  }

  private async initialize() {
    if (this.renderer || this.initializing || this.failed) return
    this.initializing = true
    for (const forceWebGL of [false, true]) {
      let candidate: WebGPURenderer | undefined
      try {
        const canvas = document.createElement('canvas')
        candidate = new WebGPURenderer({ canvas, antialias: true, alpha: true, forceWebGL })
        let timeout: ReturnType<typeof setTimeout> | undefined
        try {
          await Promise.race([
            candidate.init(),
            new Promise<never>((_, reject) => {
              timeout = setTimeout(() => reject(new Error('Graphics initialization timed out')), 8000)
            })
          ])
        } finally {
          if (timeout) clearTimeout(timeout)
        }
        this.renderer = candidate
        this.renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5))
        this.renderer.outputColorSpace = SRGBColorSpace
        this.renderer.setClearColor(0x000000, 0)
        this.host.replaceChildren(canvas)
        canvas.addEventListener('webglcontextlost', () => this.fallback())
        this.host.removeAttribute('aria-hidden')
        this.host.setAttribute('role', 'group')
        this.host.setAttribute('aria-label', 'Rotate sculpture with arrow keys or drag')
        this.host.tabIndex = 0
        this.element.dataset.renderer = forceWebGL ? 'webgl2' :
          ((candidate.backend as unknown as { isWebGPUBackend?: boolean }).isWebGPUBackend ? 'webgpu' : 'webgl2')
        this.fit()
        this.draw(0)
        this.element.dataset.ready = 'true'
        this.notify(this.playing, true)
        this.schedule()
        this.initializing = false
        return
      } catch {
        if (candidate) void candidate.dispose().catch(() => {})
        this.renderer = undefined
      }
    }
    this.initializing = false
    this.fallback()
  }

  private fallback() {
    this.failed = true
    this.element.removeAttribute('data-ready')
    this.element.dataset.renderer = 'svg'
    this.host.removeAttribute('tabindex')
    this.host.setAttribute('aria-hidden', 'true')
    cancelAnimationFrame(this.frame)
    this.frame = 0
    this.notify(false, false)
  }

  private fit() {
    const { width, height } = this.element.getBoundingClientRect()
    if (!width || !height) return
    this.camera.aspect = width / height
    const tangent = Math.tan(this.camera.fov * Math.PI / 360)
    const w = this.name === 'ribbon' ? 5.8 : 2.9
    const h = this.name === 'ribbon' ? 3.1 : 2.9
    const distance = Math.max(w / (2 * tangent * this.camera.aspect), h / (2 * tangent))
    this.camera.position.z = distance
    this.camera.updateProjectionMatrix()
    this.renderer?.setSize(width, height, false)
    this.invalidate()
  }

  private draw(time: number) {
    if (!this.renderer) return
    if (this.playing && this.lastTime) this.elapsed += Math.min((time - this.lastTime) / 1000, .05)
    this.lastTime = time
    const idle = Math.sin(this.elapsed * .55)
    this.pivot.rotation.x = this.pitch + idle * .035
    this.pivot.rotation.y = this.yaw + (this.name === 'ribbon' ? idle * .075 : this.elapsed * .13)
    this.pivot.rotation.z = this.name === 'ribbon' ? idle * .015 : -.12
    this.renderer.render(this.scene, this.camera)
    this.dirty = false
  }

  private schedule() {
    if (this.frame || !this.renderer || !this.visible || document.hidden || this.failed) return
    if (!this.playing && !this.dirty) return
    this.frame = requestAnimationFrame(time => {
      this.frame = 0
      try { this.draw(time) } catch { this.fallback(); return }
      this.schedule()
    })
  }

  private invalidate() { this.dirty = true; this.schedule() }

  setPlaying(value: boolean) {
    this.playing = value
    this.lastTime = 0
    this.notify(value, !!this.renderer && !this.failed)
    this.invalidate()
  }

  reset() {
    this.pitch = .19
    this.yaw = -.28
    this.elapsed = 0
    this.invalidate()
  }

  select(name: ModelName) {
    if (name === this.name) return
    this.pivot.remove(this.model)
    disposeModel(this.model)
    this.name = name
    this.model = createModel(name)
    this.pivot.add(this.model)
    this.reset()
    this.fit()
  }
}
