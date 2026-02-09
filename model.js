import * as THREE from 'three'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js'

// Scene
const scene = new THREE.Scene()
scene.background = new THREE.Color(0x202020)

// Camera
const camera = new THREE.PerspectiveCamera(
  75,
  window.innerWidth / window.innerHeight,
  0.1,
  100
)
camera.position.set(0, 1.5, 3)

// Renderer
const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setSize(window.innerWidth, window.innerHeight)
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
document.body.appendChild(renderer.domElement)

// Lights
scene.add(new THREE.AmbientLight(0xffffff, 0.6))
const light = new THREE.DirectionalLight(0xffffff, 1)
light.position.set(5, 5, 5)
scene.add(light)

// OrbitControls (Mouse + Touch)
const controls = new OrbitControls(camera, renderer.domElement)

// Smooth feel
controls.enableDamping = true
controls.dampingFactor = 0.05

// Limits (mobile friendly)
controls.minDistance = 1
controls.maxDistance = 10
controls.maxPolarAngle = Math.PI / 2   // stop camera going under ground

// Touch gestures
controls.touches = {
  ONE: THREE.TOUCH.ROTATE,   // 1 finger → rotate
  TWO: THREE.TOUCH.DOLLY_PAN // 2 fingers → zoom + pan
}

// Load GLB
const loader = new GLTFLoader()
loader.load('./model.glb', (gltf) => {
  const model = gltf.scene
  model.position.set(0, 0, 0)
  scene.add(model)
})

// Resize support
window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight
  camera.updateProjectionMatrix()
  renderer.setSize(window.innerWidth, window.innerHeight)
})

// Animate
function animate() {
  requestAnimationFrame(animate)
  controls.update()
  renderer.render(scene, camera)
}
animate()
