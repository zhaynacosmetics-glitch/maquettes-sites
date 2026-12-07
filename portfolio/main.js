import * as THREE from './js/three.module.js';

const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const mobile = matchMedia('(max-width: 820px)').matches;

/* ---------- 3D SCENE ---------- */
const canvas = document.getElementById('scene');
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
} catch (e) { canvas.remove(); }

if (renderer) {
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.5 : 2));
  renderer.setSize(innerWidth, innerHeight);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 100);
  camera.position.set(0, 0, 6);

  const noise = `
  vec3 mod289(vec3 x){return x-floor(x*(1./289.))*289.;}
  vec4 mod289(vec4 x){return x-floor(x*(1./289.))*289.;}
  vec4 permute(vec4 x){return mod289(((x*34.)+1.)*x);}
  vec4 taylorInvSqrt(vec4 r){return 1.79284291400159-.85373472095314*r;}
  float snoise(vec3 v){
    const vec2 C=vec2(1./6.,1./3.);const vec4 D=vec4(0.,.5,1.,2.);
    vec3 i=floor(v+dot(v,C.yyy));vec3 x0=v-i+dot(i,C.xxx);
    vec3 g=step(x0.yzx,x0.xyz);vec3 l=1.-g;vec3 i1=min(g.xyz,l.zxy);vec3 i2=max(g.xyz,l.zxy);
    vec3 x1=x0-i1+C.xxx;vec3 x2=x0-i2+C.yyy;vec3 x3=x0-D.yyy;
    i=mod289(i);
    vec4 p=permute(permute(permute(i.z+vec4(0.,i1.z,i2.z,1.))+i.y+vec4(0.,i1.y,i2.y,1.))+i.x+vec4(0.,i1.x,i2.x,1.));
    float n_=.142857142857;vec3 ns=n_*D.wyz-D.xzx;
    vec4 j=p-49.*floor(p*ns.z*ns.z);vec4 x_=floor(j*ns.z);vec4 y_=floor(j-7.*x_);
    vec4 x=x_*ns.x+ns.yyyy;vec4 y=y_*ns.x+ns.yyyy;vec4 h=1.-abs(x)-abs(y);
    vec4 b0=vec4(x.xy,y.xy);vec4 b1=vec4(x.zw,y.zw);
    vec4 s0=floor(b0)*2.+1.;vec4 s1=floor(b1)*2.+1.;vec4 sh=-step(h,vec4(0.));
    vec4 a0=b0.xzyw+s0.xzyw*sh.xxyy;vec4 a1=b1.xzyw+s1.xzyw*sh.zzww;
    vec3 p0=vec3(a0.xy,h.x);vec3 p1=vec3(a0.zw,h.y);vec3 p2=vec3(a1.xy,h.z);vec3 p3=vec3(a1.zw,h.w);
    vec4 norm=taylorInvSqrt(vec4(dot(p0,p0),dot(p1,p1),dot(p2,p2),dot(p3,p3)));
    p0*=norm.x;p1*=norm.y;p2*=norm.z;p3*=norm.w;
    vec4 m=max(.6-vec4(dot(x0,x0),dot(x1,x1),dot(x2,x2),dot(x3,x3)),0.);m=m*m;
    return 42.*dot(m*m,vec4(dot(p0,x0),dot(p1,x1),dot(p2,x2),dot(p3,x3)));
  }`;

  const uniforms = {
    uTime: { value: 0 },
    uMouse: { value: new THREE.Vector2() },
    uAmp: { value: 0.32 },
  };

  // Morphing core (glassy shell)
  const coreGeo = new THREE.IcosahedronGeometry(1.35, mobile ? 40 : 80);
  const coreMat = new THREE.ShaderMaterial({
    uniforms, transparent: true, depthWrite: false,
    vertexShader: noise + `
      uniform float uTime; uniform vec2 uMouse; uniform float uAmp;
      varying vec3 vN; varying vec3 vV; varying float vD;
      void main(){
        float d = snoise(normal*1.4 + vec3(uTime*.25, uTime*.18, 0.) + vec3(uMouse*.6,0.));
        d += .45*snoise(normal*3.2 - uTime*.3);
        vD = d;
        vec3 p = position + normal * d * uAmp;
        vec4 mv = modelViewMatrix * vec4(p,1.);
        vN = normalize(normalMatrix * normal); vV = -mv.xyz;
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `
      varying vec3 vN; varying vec3 vV; varying float vD; uniform float uTime;
      void main(){
        float f = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.2);
        vec3 c1 = vec3(.47,.94,1.); vec3 c2 = vec3(.55,.36,1.); vec3 c3 = vec3(1.,.31,.64);
        vec3 col = mix(c2, c1, smoothstep(-.6,.8,vD + sin(uTime*.4)*.3));
        col = mix(col, c3, smoothstep(.35,1.,vN.y*.5+.5) * .55);
        float a = f*.95 + .06;
        gl_FragColor = vec4(col * (.25 + f*1.6), a);
      }`,
  });
  const core = new THREE.Mesh(coreGeo, coreMat);

  // Wireframe skin
  const wireMat = new THREE.ShaderMaterial({
    uniforms, wireframe: true, transparent: true, depthWrite: false,
    vertexShader: noise + `
      uniform float uTime; uniform vec2 uMouse; uniform float uAmp; varying float vD;
      void main(){
        float d = snoise(normal*1.4 + vec3(uTime*.25, uTime*.18, 0.) + vec3(uMouse*.6,0.));
        d += .45*snoise(normal*3.2 - uTime*.3); vD=d;
        vec3 p = position + normal * (d * uAmp + .04);
        gl_Position = projectionMatrix * modelViewMatrix * vec4(p,1.);
      }`,
    fragmentShader: `varying float vD; void main(){ gl_FragColor = vec4(mix(vec3(.47,.94,1.),vec3(1.,.4,.8),vD*.5+.5), .07); }`,
  });
  const wire = new THREE.Mesh(new THREE.IcosahedronGeometry(1.35, mobile ? 12 : 20), wireMat);

  const blob = new THREE.Group();
  blob.add(core, wire);
  scene.add(blob);

  // Orbit rings
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x78f0ff, transparent: true, opacity: .18 });
  const rings = new THREE.Group();
  [2.05, 2.45].forEach((r, i) => {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(r, .004, 8, 200), ringMat.clone());
    ring.rotation.x = Math.PI / 2 + (i ? .35 : -.25);
    ring.rotation.y = i ? .4 : -.2;
    if (i) ring.material.color.set(0xff6ad5);
    rings.add(ring);
  });
  // Orbiting nodes
  const nodes = [];
  for (let i = 0; i < 3; i++) {
    const n = new THREE.Mesh(new THREE.SphereGeometry(.035, 16, 16), new THREE.MeshBasicMaterial({ color: i % 2 ? 0xff6ad5 : 0x78f0ff }));
    nodes.push({ m: n, r: i === 1 ? 2.45 : 2.05, s: .3 + i * .12, o: i * 2.1, ring: rings.children[i === 1 ? 1 : 0] });
    rings.children[i === 1 ? 1 : 0].add(n);
  }
  blob.add(rings);

  // Particle field
  const count = mobile ? 900 : 2200;
  const pos = new Float32Array(count * 3);
  const seeds = new Float32Array(count);
  for (let i = 0; i < count; i++) {
    const r = 3 + Math.random() * 9;
    const t = Math.random() * Math.PI * 2, p = Math.acos(2 * Math.random() - 1);
    pos[i * 3] = r * Math.sin(p) * Math.cos(t);
    pos[i * 3 + 1] = r * Math.sin(p) * Math.sin(t);
    pos[i * 3 + 2] = r * Math.cos(p) - 3;
    seeds[i] = Math.random();
  }
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  pGeo.setAttribute('seed', new THREE.BufferAttribute(seeds, 1));
  const pMat = new THREE.ShaderMaterial({
    uniforms: { uTime: uniforms.uTime, uPR: { value: renderer.getPixelRatio() } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `attribute float seed; uniform float uTime; uniform float uPR; varying float vS;
      void main(){ vS=seed; vec3 p=position; p.y += sin(uTime*.3 + seed*20.)*.15;
        vec4 mv = modelViewMatrix*vec4(p,1.); gl_PointSize = (1.2+seed*2.4)*uPR*(6./-mv.z); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `varying float vS; uniform float uTime;
      void main(){ float d=length(gl_PointCoord-.5); if(d>.5) discard;
        float tw=.55+.45*sin(uTime*1.5+vS*40.);
        vec3 c=mix(vec3(.47,.94,1.),vec3(.7,.5,1.),vS);
        gl_FragColor=vec4(c,(1.-d*2.)*.7*tw); }`,
  });
  const particles = new THREE.Points(pGeo, pMat);
  scene.add(particles);

  // Interaction
  const mouse = new THREE.Vector2(), target = new THREE.Vector2();
  addEventListener('pointermove', e => { target.set(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight) * 2 + 1); });
  let scrollY = scrollY0();
  function scrollY0() { return window.scrollY || 0; }
  addEventListener('scroll', () => { scrollY = scrollY0(); }, { passive: true });

  function layout() {
    renderer.setSize(innerWidth, innerHeight);
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', layout);

  const clock = new THREE.Clock();
  let visible = true;
  document.addEventListener('visibilitychange', () => { visible = !document.hidden; });

  function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    const t = reduce ? 0 : clock.getElapsedTime();
    uniforms.uTime.value = t;
    mouse.lerp(target, .05);
    uniforms.uMouse.value.copy(mouse);

    const vh = innerHeight;
    const prog = Math.min(scrollY / vh, 1);           // hero -> rest
    const deep = scrollY / (document.body.scrollHeight - vh || 1);
    const baseX = mobile ? 0.85 : 2.15;
    blob.position.x = THREE.MathUtils.lerp(baseX, mobile ? 0.6 : 2.7, prog);
    blob.position.y = (mobile ? 1.95 : 0) + prog * (mobile ? -.8 : .3);
    const s = (mobile ? .62 : .9) * (1 - prog * .25);
    blob.scale.setScalar(s);
    blob.rotation.y = t * .12 + mouse.x * .5 + deep * 4;
    blob.rotation.x = mouse.y * .35 + deep * 1.5;
    rings.rotation.z = t * .1;
    nodes.forEach(n => { const a = t * n.s + n.o; n.m.position.set(Math.cos(a) * n.r, Math.sin(a) * n.r, 0); });
    uniforms.uAmp.value = .26 + Math.sin(t * .5) * .06 + prog * .1;
    coreMat.opacity = 1 - prog * .4;
    canvas.style.opacity = String((mobile ? .8 : 1) - Math.min(prog, 1) * (mobile ? .4 : .45));

    particles.rotation.y = t * .015 + mouse.x * .08;
    particles.rotation.x = mouse.y * .05;
    particles.position.y = deep * 3;
    camera.position.x += (mouse.x * .25 - camera.position.x) * .04;
    camera.position.y += (mouse.y * .2 - camera.position.y) * .04;
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
  }
  frame();
}

/* ---------- REVEAL ---------- */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* ---------- TYPED WORDS ---------- */
const typed = document.querySelector('.typed');
if (typed && !reduce) {
  const words = typed.dataset.words.split('|');
  let w = 0, c = words[0].length, del = true;
  setTimeout(function tick() {
    const word = words[w];
    if (del) { c--; if (c <= 0) { del = false; w = (w + 1) % words.length; } }
    else { c++; if (c >= words[w].length) { del = true; typed.textContent = words[w]; return setTimeout(tick, 2400); } }
    typed.textContent = words[w].slice(0, Math.max(c, 0)) || '​';
    setTimeout(tick, del ? 35 : 70);
  }, 3200);
}

/* ---------- POINTER FX (desktop) ---------- */
if (matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce) {
  const glow = document.querySelector('.cursor-glow');
  let gx = innerWidth / 2, gy = innerHeight / 2, cx = gx, cy = gy;
  addEventListener('pointermove', e => { gx = e.clientX; gy = e.clientY; });
  (function g() { cx += (gx - cx) * .12; cy += (gy - cy) * .12; glow.style.transform = `translate(${cx}px,${cy}px)`; requestAnimationFrame(g); })();

  document.querySelectorAll('.tilt').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.style.setProperty('--mx', x * 100 + '%'); el.style.setProperty('--my', y * 100 + '%');
      el.style.transform = `perspective(1200px) rotateX(${(.5 - y) * 6}deg) rotateY(${(x - .5) * 8}deg)`;
    });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });

  document.querySelectorAll('.magnetic').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      el.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .2}px,${(e.clientY - r.top - r.height / 2) * .3}px)`;
    });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
}

/* ---------- CAROUSELS (vrais écrans) ---------- */
document.querySelectorAll('.carousel').forEach(root => {
  const items = JSON.parse(root.dataset.items);
  const kind = root.dataset.kind === 'phone' ? 'c-phone' : root.dataset.kind === 'wide' ? 'c-wide' : root.dataset.kind === 'post' ? 'c-post' : 'c-sheet';
  const wide = kind === 'c-wide';
  const n = items.length;
  root.innerHTML = `<div class="c-stage" role="group" aria-roledescription="carrousel" aria-label="Écrans de ${root.dataset.label}"></div>
    <div class="c-cap mono" aria-live="polite"></div>
    <div class="c-ui"><button class="c-btn c-prev" aria-label="Écran précédent">←</button><div class="c-dots"></div><button class="c-btn c-next" aria-label="Écran suivant">→</button></div>`;
  const stage = root.querySelector('.c-stage'), dots = root.querySelector('.c-dots'), cap = root.querySelector('.c-cap');
  const slides = items.map(([src, label], i) => {
    const s = document.createElement('div');
    s.className = 'c-slide ' + kind;
    s.innerHTML = `<img src="${src}" alt="${root.dataset.label} : ${label}" loading="${i < 3 ? 'eager' : 'lazy'}" decoding="async" draggable="false">`;
    s.addEventListener('click', () => { if (!moved) go(i); });
    stage.appendChild(s);
    const d = document.createElement('button'); d.setAttribute('aria-label', 'Écran ' + (i + 1)); d.addEventListener('click', () => go(i)); dots.appendChild(d);
    return s;
  });
  const prog = document.createElement('div'); prog.className = 'c-progress'; prog.innerHTML = '<i></i>'; stage.appendChild(prog);
  const bar = prog.firstChild;
  let cur = 0, timer = null, hover = false, inView = false;
  const DUR = 3800;
  function render() {
    const narrow = stage.clientWidth < 560;
    let gap = narrow ? stage.clientWidth * 0.36 : Math.min(stage.clientWidth * 0.26, 210);
    if (wide) {
      const w = Math.min(stage.clientWidth * (narrow ? 0.9 : 0.74), 980), h = Math.round(w * 9 / 16);
      slides.forEach(s => { s.style.setProperty('--sw', w + 'px'); s.style.setProperty('--sh', h + 'px'); });
      stage.style.height = (h + 50) + 'px';
      gap = narrow ? w * 0.55 : w * 0.42;
    }
    slides.forEach((s, i) => {
      let o = i - cur; if (o > n / 2) o -= n; if (o < -n / 2) o += n;
      const a = Math.abs(o);
      s.style.transform = `translateX(${o * gap}px) translateZ(${-a * (wide ? 260 : 170)}px) rotateY(${-o * (wide ? 38 : 32)}deg) scale(${1 - a * 0.06})`;
      s.style.opacity = a > 2 ? 0 : a === 2 ? 0.35 : a === 1 ? 0.75 : 1;
      s.style.filter = a ? `brightness(${0.55 - a * 0.08}) saturate(.8)` : 'none';
      s.style.zIndex = 10 - a;
      s.style.pointerEvents = a > 1 ? 'none' : 'auto';
      s.classList.toggle('is-active', a === 0);
      s.setAttribute('aria-hidden', a ? 'true' : 'false');
    });
    [...dots.children].forEach((d, i) => d.classList.toggle('on', i === cur));
    cap.innerHTML = `<b>${String(cur + 1).padStart(2, '0')}</b> / ${String(n).padStart(2, '0')} · ${items[cur][1]}`;
  }
  function go(i) { cur = (i + n) % n; render(); restart(); }
  function restart() {
    clearTimeout(timer); bar.classList.remove('run'); void bar.offsetWidth;
    if (reduce || hover || !inView) return;
    bar.style.setProperty('--dur', DUR + 'ms'); bar.classList.add('run');
    timer = setTimeout(() => go(cur + 1), DUR);
  }
  root.querySelector('.c-prev').addEventListener('click', () => go(cur - 1));
  root.querySelector('.c-next').addEventListener('click', () => go(cur + 1));
  root.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hover = true; restart(); } });
  root.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') { hover = false; restart(); } });
  root.tabIndex = 0;
  root.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(cur - 1); if (e.key === 'ArrowRight') go(cur + 1); });
  // swipe / drag
  let sx = 0, sy = 0, down = false, moved = false;
  stage.addEventListener('pointerdown', e => { down = true; moved = false; sx = e.clientX; sy = e.clientY; });
  addEventListener('pointermove', e => { if (down && Math.abs(e.clientX - sx) > 8 && Math.abs(e.clientX - sx) > Math.abs(e.clientY - sy)) moved = true; });
  addEventListener('pointerup', e => {
    if (!down) return; down = false;
    const dx = e.clientX - sx;
    if (moved && Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1));
    setTimeout(() => { moved = false; }, 0);
  });
  new IntersectionObserver(es => { inView = es[0].isIntersecting; restart(); }, { threshold: .35 }).observe(root);
  addEventListener('resize', render);
  render();
});
