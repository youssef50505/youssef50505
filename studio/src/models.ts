import {
  BoxGeometry, BufferGeometry, DoubleSide, EdgesGeometry, ExtrudeGeometry,
  Float32BufferAttribute, Group, Line, LineBasicMaterial, LineSegments, Mesh,
  MeshStandardNodeMaterial, Shape, SphereGeometry, TorusGeometry, CylinderGeometry,
  Vector3, type BufferAttribute
} from 'three/webgpu'
import { color, mix, positionLocal } from 'three/tsl'

export type ModelName = 'ribbon' | 'pharmacy' | 'mars' | 'learning' | 'fiber'
const enamel = (hex: string, roughness = .34, metalness = .18) =>
  new MeshStandardNodeMaterial({ color: hex, roughness, metalness, side: DoubleSide })

function part(geometry: BufferGeometry, material: MeshStandardNodeMaterial, x = 0, y = 0, z = 0) {
  const mesh = new Mesh(geometry, material)
  mesh.position.set(x, y, z)
  return mesh
}

function ribbon() {
  const group = new Group()
  const center = (t: number) => new Vector3(
    2.35 * t, .70 * Math.sin(1.45 * Math.PI * t), .58 * Math.cos(1.45 * Math.PI * t)
  )
  const point = (t: number, u: number, side: number) => {
    const tangent = center(t + .0001).sub(center(t - .0001)).normalize()
    const normal = new Vector3().crossVectors(tangent, new Vector3(0, 0, 1)).normalize()
    normal.applyAxisAngle(tangent, 1.1 * Math.PI * t)
    const binormal = new Vector3().crossVectors(tangent, normal).normalize()
    return center(t).addScaledVector(normal, u * .62 * (.8 + .2 * Math.cos(Math.PI * t)))
      .addScaledVector(binormal, side * .045)
  }
  const positions: number[] = [], indices: number[] = []
  const surface = (u0: number, u1: number, s0: number, s1: number, steps: number) => {
    const start = positions.length / 3
    for (let i = 0; i <= 160; i++) {
      for (let j = 0; j <= steps; j++) {
        const f = j / steps
        const p = point(-1 + 2 * i / 160, u0 + (u1 - u0) * f, s0 + (s1 - s0) * f)
        positions.push(p.x, p.y, p.z)
      }
    }
    for (let i = 0; i < 160; i++) for (let j = 0; j < steps; j++) {
      const a = start + i * (steps + 1) + j, b = a + steps + 1
      indices.push(a, b, a + 1, b, b + 1, a + 1)
    }
  }
  surface(-1, 1, 1, 1, 12)
  surface(1, -1, -1, -1, 12)
  surface(-1, -1, -1, 1, 1)
  surface(1, 1, 1, -1, 1)
  const geometry = new BufferGeometry()
  geometry.setAttribute('position', new Float32BufferAttribute(positions, 3))
  geometry.setIndex(indices)
  geometry.computeVertexNormals()
  const material = enamel('#dc5332', .32, .24)
  material.colorNode = mix(color('#bf3e27'), color('#ffad68'),
    positionLocal.x.add(2.35).div(4.7).clamp(0, 1))
  group.add(part(geometry, material))
  const lineMaterial = new LineBasicMaterial({ color: '#743321', transparent: true, opacity: .38 })
  for (const u of [-.82, .82]) {
    const points = Array.from({ length: 161 }, (_, i) => point(-1 + 2 * i / 160, u, 1.04))
    group.add(new Line(new BufferGeometry().setFromPoints(points), lineMaterial))
  }
  return group
}

function crossShape() {
  const s = new Shape()
  const points = [[-.25,-.85],[.25,-.85],[.25,-.25],[.85,-.25],[.85,.25],[.25,.25],
    [.25,.85],[-.25,.85],[-.25,.25],[-.85,.25],[-.85,-.25],[-.25,-.25]]
  s.moveTo(points[0][0], points[0][1])
  for (const [x, y] of points.slice(1)) s.lineTo(x, y)
  s.closePath()
  return s
}

function pharmacy() {
  const group = new Group()
  const geometry = new ExtrudeGeometry(crossShape(), {
    depth: .19, bevelEnabled: true, bevelThickness: .035, bevelSize: .035, bevelSegments: 3
  })
  group.add(part(geometry, enamel('#3446a1'), 0, 0, -.43))
  group.add(part(geometry, enamel('#ef9b58'), 0, 0, -.13))
  group.add(part(geometry, enamel('#db4e2c'), 0, 0, .17))
  return group
}

function mars() {
  const group = new Group()
  const sphere = new SphereGeometry(.79, 64, 40)
  const position = sphere.getAttribute('position') as BufferAttribute
  for (let i = 0; i < position.count; i++) {
    const x = position.getX(i), y = position.getY(i), z = position.getZ(i)
    const f = 1 + .015 * Math.sin(18*x + 8*z) * Math.cos(14*y - 3*x)
    position.setXYZ(i, x*f, y*f, z*f)
  }
  sphere.computeVertexNormals()
  group.add(part(sphere, enamel('#ce5a32', .8, .02)))
  const orbit = part(new TorusGeometry(1.08, .027, 10, 96), enamel('#efac62', .28, .32))
  orbit.rotation.set(.72, -.22, -.15)
  group.add(orbit)
  const grid = new LineSegments(new EdgesGeometry(new SphereGeometry(.798, 24, 12), 12),
    new LineBasicMaterial({ color: '#722a20', transparent: true, opacity: .35 }))
  group.add(grid)
  return group
}

function learning() {
  const group = new Group()
  for (const side of [-1, 1]) {
    for (let layer = 0; layer < 4; layer++) {
      const positions: number[] = [], indices: number[] = []
      for (let i = 0; i <= 20; i++) for (let j = 0; j <= 1; j++) {
        const u = i / 20
        positions.push(side * (.025 + .92*u), -.67 + 1.34*j,
          .20*Math.sin(Math.PI*u) - .19*u - layer*.055)
      }
      for (let i = 0; i < 20; i++) {
        const a = 2*i
        indices.push(a, a+2, a+1, a+2, a+3, a+1)
      }
      const geometry = new BufferGeometry()
      geometry.setAttribute('position', new Float32BufferAttribute(positions, 3))
      geometry.setIndex(indices)
      geometry.computeVertexNormals()
      group.add(part(geometry, enamel(layer === 3 ? '#3446a1' : layer === 0 ? '#f1ca93' : '#d88b50')))
    }
  }
  group.add(part(new BoxGeometry(.055, 1.37, .22), enamel('#a63824'), 0, 0, -.13))
  return group
}

function fiber() {
  const group = new Group()
  const layers = [
    { r: .91, length: .75, z: -.31, color: '#3446a1' },
    { r: .69, length: .98, z: -.17, color: '#db4e2c' },
    { r: .47, length: 1.22, z: -.04, color: '#f0a35e' },
    { r: .25, length: 1.46, z: .09, color: '#f2d09b' }
  ]
  for (const layer of layers) {
    const tube = part(new CylinderGeometry(layer.r, layer.r, layer.length, 64, 1, true),
      enamel(layer.color), 0, 0, layer.z)
    tube.rotation.x = Math.PI/2
    group.add(tube)
    const rim = part(new TorusGeometry(layer.r, .035, 12, 64), enamel(layer.color),
      0, 0, layer.z + layer.length/2)
    group.add(rim)
  }
  group.rotation.y = -.38
  group.rotation.x = .19
  return group
}

export function createModel(name: ModelName): Group {
  switch (name) {
    case 'ribbon': return ribbon()
    case 'pharmacy': return pharmacy()
    case 'mars': return mars()
    case 'learning': return learning()
    case 'fiber': return fiber()
  }
}

export function disposeModel(model: Group) {
  const geometries = new Set<BufferGeometry>()
  const materials = new Set<MeshStandardNodeMaterial | LineBasicMaterial>()
  model.traverse(object => {
    if (object instanceof Mesh || object instanceof Line || object instanceof LineSegments) {
      geometries.add(object.geometry)
      const list = Array.isArray(object.material) ? object.material : [object.material]
      for (const material of list) materials.add(material as MeshStandardNodeMaterial | LineBasicMaterial)
    }
  })
  geometries.forEach(geometry => geometry.dispose())
  materials.forEach(material => material.dispose())
}
