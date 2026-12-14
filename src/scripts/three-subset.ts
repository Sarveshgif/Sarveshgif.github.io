// Only the parts of three.js the tunnel uses, so the bundle stays small.
export {
  WebGLRenderer, Scene, FogExp2, PerspectiveCamera, BoxGeometry, BufferGeometry, BufferAttribute,
  MeshBasicMaterial, InstancedMesh, Color, Object3D, Vector3, Vector2, LineSegments,
  EdgesGeometry, LineBasicMaterial, Raycaster, Points, PointsMaterial, AdditiveBlending,
} from 'three';
