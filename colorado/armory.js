/* PART 2, piece 3: the workbench, the Arc Pistol (W2), Fortnite-style aiming and shooting, the bunker range,
   and that night: The Smile in the static. The second orb jumps onto the gun by itself; Crushy did not plan that. */
const POSE = { k: null, u: 0, f: .2 };
const BENCH = { x: 2, z: -8.2 }, TVP = { x: 4.4, z: -8.6 }, LANE = { x: -4, z: 6.5 };
/* the gun, in its own frame: x forward along the barrel, y up */
const gunM = (() => { const g = new Geo(), l = new Geo(), dk = hex('#20252b'), gr = hex('#3a424b');
  g.box(-.11, .16, -.03, .04, -.028, .028, dk, false); g.box(-.1, .14, .04, .05, -.02, .02, gr, false);
  for (let i = 0; i < 3; i++) g.box(.0+i*.035, .02+i*.035, -.012, .012, .028, .031, hex('#0c0e10'), false);
  { const q = (x, y) => [x, y, 0]; for (const z of [-.024, .024]) { const a = [-.09, -.03], b = [-.04, -.03], c = [-.065, -.15], d = [-.115, -.145]; g.quad([a[0], a[1], z], [b[0], b[1], z], [c[0], c[1], z], [d[0], d[1], z], gr); g.quad([d[0], d[1], z], [c[0], c[1], z], [b[0], b[1], z], [a[0], a[1], z], gr); } g.box(-.115, -.04, -.15, -.03, -.024, -.023, gr, false); g.box(-.115, -.04, -.15, -.03, .023, .024, gr, false); }
  g.cyl([.2, .005, 0], .012, .012, .12, 'x', gr, 8, false);
  for (let i = 0; i < 5; i++) l.cyl([.165+i*.022, .005, 0], .03, .03, .008, 'x', [1, 1, 1], 14, false);
  l.box(.26, .34, .0, .01, -.006, .006, [1, 1, 1], false); l.box(.3, .36, .01, .045, -.005, .005, [1, 1, 1], false);
  g.cyl([-.04, .06, 0], .028, .03, .025, 'y', gr, 12, false);
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
const benchM = (() => { const g = new Geo(), w = hex('#6b5440'), mt = hex('#4a5058'), dk = hex('#1a1d21');
  g.box(BENCH.x-1.7, BENCH.x+1.7, .95, 1.03, BENCH.z-.55, BENCH.z+.55, w, false); for (const [dx, dz] of [[-1.6, -.45], [1.6, -.45], [-1.6, .45], [1.6, .45]]) g.box(BENCH.x+dx-.05, BENCH.x+dx+.05, 0, .95, BENCH.z+dz-.05, BENCH.z+dz+.05, mt, false);
  g.box(BENCH.x-1.7, BENCH.x+1.7, .25, .3, BENCH.z-.5, BENCH.z+.5, mt, false); g.box(BENCH.x-1.7, BENCH.x+1.7, 1.03, 2.2, BENCH.z-.6, BENCH.z-.55, hex('#3b4148'), false);
  for (let i = 0; i < 6; i++) g.box(BENCH.x-1.4+i*.5, BENCH.x-1.35+i*.5, 1.5, 1.85, BENCH.z-.55, BENCH.z-.5, dk, false); g.cyl([BENCH.x+1.2, 1.1, BENCH.z+.1], .09, .09, .14, 'y', hex('#8b2a22'), 10, false); g.box(BENCH.x-1.3, BENCH.x-.8, 1.03, 1.1, BENCH.z-.1, BENCH.z+.25, hex('#c8a227'), false);
  /* old TV on a crate */ g.box(TVP.x-.45, TVP.x+.45, 0, .7, TVP.z-.4, TVP.z+.4, hex('#5d4a35'), false); g.box(TVP.x-.42, TVP.x+.42, .7, 1.4, TVP.z-.35, TVP.z+.3, hex('#2a2722'), false);
  /* the range: a mat to stand on, crates, a hay wall at the back */ g.box(LANE.x-.6, LANE.x+.6, 0, .02, LANE.z-.6, LANE.z+.6, hex('#b0362c'), false);
  g.box(-21.2, -20.4, 0, 3, 3.4, 9.6, hex('#8b7a4a'), false); for (const z of [4.6, 6.5, 8.4]) g.box(-19.5, -18.7, 0, .8, z-.4, z+.4, hex('#5d4a35'), false);
  return gfx.mesh(g); })();
const tvL = (() => { const l = new Geo(); l.box(TVP.x-.34, TVP.x+.34, .78, 1.32, TVP.z+.3, TVP.z+.31, [1, 1, 1], false); return gfx.mesh(l); })();
const canM = (() => { const g = new Geo(); g.cyl([0, .16, 0], .085, .085, .32, 'y', hex('#b8c2cc'), 12, false); g.cyl([0, .16, 0], .088, .088, .18, 'y', hex('#c03a2e'), 12, false); return gfx.mesh(g); })();
const rTireM = (() => { const g = new Geo(); lathe(g, [[.22, -.14], [.38, -.12], [.4, 0], [.38, .12], [.22, .14], [.2, 0], [.22, -.14]], 20, hex('#18191b')); return gfx.mesh(g); })();
const swatM = (() => { const g = new Geo(), c = hex('#a8865a'), b = hex('#1d2430'); g.box(-.3, .3, .1, 1.3, -.01, .01, c, false); g.box(-.14, .14, 1.3, 1.62, -.01, .01, c, false); g.box(-.28, .28, .55, 1.25, .01, .02, b, false); g.box(-.15, .15, 1.45, 1.66, .01, .02, b, false); g.box(-.06, .06, 0, .1, -.08, .08, c, false); return gfx.mesh(g); })();
const TGT = () => [
  ...[4.6, 6.5, 8.4].map((z, i) => ({ k: 'can', x: -19.1, y: .96, z: z-.15, r: .2, n: 1 })), { k: 'can', x: -19.1, y: .96, z: 6.85, r: .2, n: 1 },
  { k: 'tire', x: -15, y: .4, z: 4.2, r: .42, n: 1 }, { k: 'tire', x: -16.5, y: .4, z: 9.2, r: .42, n: 1 },
  { k: 'swat', x: -17.2, y: .9, z: 7.4, r: .45, n: 3 } ];
const GN = { drawn: 0, aim: 0, zoom: 0, ammo: 6, max: 6, rel: 0, kick: 0, cool: 0, hold: -1, fx: [], hits: 0, shots: 0, t0: 0, tg: null, down: 0, first: 0, mk: 0,
  ctrl() { return clampN((J.act?.gHits || 0)/10, 0, 1); },
  dir() { const a = S.look, p = clampN(-S.tilt*.9+.08, -.6, .6); return [Math.cos(a)*Math.cos(p), Math.sin(p), Math.sin(a)*Math.cos(p)]; },
  cam: null };
const gCam = (r, asp) => { if (!GN.drawn || CUT || GN.aim < .02) return null; const d = GN.dir(), R = V.norm(V.cross(d, [0, 1, 0])), k = ease(GN.aim), z = GN.zoom, kk = GN.kick;
  const sh = V.add([-d[0]*1.7*(1-z)+R[0]*.55*(1-z), guy.y+1.68-z*.1, -d[2]*1.7*(1-z)+R[2]*.55*(1-z)], V.mul(d, z*.35));
  const e = V.add(sh, [0, kk*.06, 0]), t = V.add(e, V.add(V.mul(d, 12), [0, kk*.9, 0])); return [e, t, (z ? .32 : asp < 1 ? 1.0 : .8)]; };
GN.cam = gCam;
/* hand of the gun arm (the other arm wears the gauntlet) */
const handG = () => { if (!SU || S.inside) return null; const B = meT(), e = M.pt(B, jnt(SU.M, 22, [.48, 1.44, -.055])), w = M.pt(B, jnt(SU.M, 22, [.76, 1.405, .065])), q = M.pt(B, jnt(SU.M, 22, [.6, 1.64, 0])), X = V.norm(V.sub(w, e)), Z = V.norm(V.cross(X, V.sub(q, e))), Y2 = V.cross(Z, X); return [...X, 0, ...Y2, 0, ...Z, 0, ...w, 1]; };
/* screen bits: crosshair, scope, buttons */
const gUI = (() => { const st = document.createElement('style'); st.textContent = `#gunui{position:fixed;right:calc(14px + env(safe-area-inset-right));bottom:calc(150px + env(safe-area-inset-bottom));display:flex;flex-direction:column;gap:9px;align-items:flex-end;z-index:30}#gunui button{border:0;border-radius:16px;color:#fff;font-weight:800;font-size:14px;background:linear-gradient(135deg,#7a3dff,#2bc7ff);box-shadow:0 0 14px #9b5cff88;padding:0}#gFire{width:84px;height:84px;border-radius:42px!important;font-size:17px!important;background:radial-gradient(circle,#ff5ad9,#7a3dff)!important}#gAim,#gZoom,#gRel{width:72px;height:40px}#gAmmo{color:#fff;font:800 15px system-ui;text-shadow:0 0 6px #000}#xh{position:fixed;left:50%;top:50%;width:34px;height:34px;margin:-17px 0 0 -17px;pointer-events:none;z-index:29}#xh i{position:absolute;background:#fff;box-shadow:0 0 4px #000}#xh .a{left:16px;top:0;width:2px;height:10px}#xh .b{left:16px;bottom:0;width:2px;height:10px}#xh .c{top:16px;left:0;height:2px;width:10px}#xh .d{top:16px;right:0;height:2px;width:10px}#xh .x{left:5px;top:16px;width:24px;height:2px;background:#ff3b3b;opacity:0;transform:rotate(45deg)}#xh .y{left:5px;top:16px;width:24px;height:2px;background:#ff3b3b;opacity:0;transform:rotate(-45deg)}#scp{position:fixed;inset:0;pointer-events:none;z-index:28;background:radial-gradient(circle at 50% 50%,rgba(60,255,120,.10) 0 34vmin,rgba(0,0,0,.96) 35vmin);mix-blend-mode:normal}#scp:after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 2px,transparent 2px 4px)}#chg{position:fixed;left:50%;top:calc(50% + 26px);width:60px;height:5px;margin-left:-30px;border-radius:3px;background:#0006;z-index:29;pointer-events:none}@keyframes gli{0%,100%{transform:none;filter:none}12%{transform:translate(-6px,2px) skewX(8deg);filter:hue-rotate(60deg)}14%{transform:none}37%{transform:translate(5px,-3px);clip-path:inset(20% 0 30% 0)}39%{clip-path:none;transform:none}63%{transform:scaleY(1.06) translate(0,4px);filter:contrast(2)}65%{transform:none;filter:none}81%{opacity:.4}83%{opacity:1}}#qface.glitch{animation:gli .9s steps(1) infinite}#chg b{display:block;height:100%;width:0;border-radius:3px;background:linear-gradient(90deg,#c47bff,#fff)}`; document.head.append(st);
  const u = document.createElement('div'); u.id = 'gunui'; u.hidden = true; u.innerHTML = '<span id="gAmmo"></span><button id="gRel">Reload</button><button id="gZoom">Scope</button><button id="gAim">Aim</button><button id="gFire">Fire</button>'; $('ui').append(u);
  const x = document.createElement('div'); x.id = 'xh'; x.hidden = true; x.innerHTML = '<i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i><i class="x"></i><i class="y"></i>'; $('ui').append(x);
  const s = document.createElement('div'); s.id = 'scp'; s.hidden = true; $('ui').append(s); const c = document.createElement('div'); c.id = 'chg'; c.hidden = true; c.innerHTML = '<b></b>'; $('ui').append(c);
  const stop = e => { e.preventDefault(); e.stopPropagation(); };
  $('gAim').onpointerdown = e => { stop(e); GN.aimOn = !GN.aimOn; if (!GN.aimOn) GN.zoom = 0; tone([440]); };
  $('gZoom').onpointerdown = e => { stop(e); GN.aimOn = true; GN.zoom = GN.zoom ? 0 : 1; tone([660]); };
  $('gRel').onpointerdown = e => { stop(e); gReload(); };
  $('gFire').onpointerdown = e => { stop(e); if (GN.down > 0) return; GN.aimOn = true; GN.hold = 0; };
  $('gFire').onpointerup = $('gFire').onpointercancel = e => { stop(e); if (GN.hold >= 0) { const ch = GN.hold > .6; GN.hold = -1; gFire(ch); } };
  return { u, x, s, c }; })();
function gReload() { if (GN.rel > 0 || GN.ammo === GN.max || GN.down > 0) return; GN.rel = 1.1; zap(900, 300, .12, .06, 'square'); setTimeout(() => zap(300, 1200, .2, .07, 'sine'), 650); }
function gFire(ch) { if (!GN.drawn || GN.rel > 0 || GN.cool > 0 || GN.down > 0 || CUT) return; if (GN.ammo <= 0) { zap(120, 100, .08, .05, 'square'); say('Empty. Reload.'); return; }
  GN.ammo--; GN.cool = .28; GN.shots++; const first = !J.act.gFirst, k = first ? 1.4 : (1-GN.ctrl()*.75)*(ch ? 1.4 : 1); GN.kick = Math.min(1.2, GN.kick+.55*k);
  const d = GN.dir(); S.tilt -= .05*k; const _d = 0, e = [guy.x, guy.y+1.68, guy.z]; let best = null, bd = 60; for (const t of (R_?.targets ? R_.targets() : GN.tg) || []) { if (t.dead) continue; const o = V.sub([t.x, t.y, t.z], e), s = V.dot(o, d); if (s < 0) continue; const m = V.len(V.sub(o, V.mul(d, s))); if (m < t.r*(ch ? 1.6 : 1)+(GN.zoom ? .02 : .06) && s < bd) { bd = s; best = t; } }
  let end = V.add(e, V.mul(d, bd)); if (!best) { for (let s = 1; s < 60; s += .5) { const q = V.add(e, V.mul(d, s)); if (R_?.targets) { if (R_.solid(q[0], q[2], .05) || q[1] < 0 || q[1] > (R_.top || 10)) { end = q; break; } continue; } if (Math.abs(q[0]) > 24.4 || Math.abs(q[2]) > 12.8 || q[1] < 0 || q[1] > 10) { end = q; break; } if (q[0] < -20.4 && q[2] > 3.4 && q[2] < 9.6 && q[1] < 3) { end = q; break; } } }
  const H = handG(), mz = H ? M.pt(H, [.36, .01, 0]) : V.add(e, [0, -.25, 0]); const mzA = V.add(mz, [cx(), 0, cz()]);
  GN.fx.push({ a: mzA, b: end, t: 0, big: first || ch }); zap(first ? 60 : ch ? 90 : 220, first ? 1400 : 900, first ? .8 : .25, first ? .22 : .1, 'sawtooth'); noiseHit(2500, 1.5, first ? .3 : .12, first ? 1 : .25);
  if (best && best.hit) { GN.mk = .3; zap(1300, 1700, .06, .06, 'square'); best.hit(ch, d); } else if (best) { best.n -= ch ? 3 : 1; GN.mk = .3; zap(1300, 1700, .06, .06, 'square'); if (best.n <= 0) { best.dead = 1; best.vy = 2+Math.random()*2; best.vx = d[0]*4; best.vz = d[2]*4; best.spin = 0; GN.hits++; J.act.gHits = (J.act.gHits || 0)+1; for (let i = 0; i < 10; i++) puff(best.x, best.y, best.z, [.8, .5, 1], .7, .08, .7, (Math.random()-.5)*4, Math.random()*3, (Math.random()-.5)*4, 1); } }
  if (first) { J.act.gFirst = 1; saveJ(); GN.down = 2.6; GN.aimOn = false; GN.zoom = 0; GN.push = [-d[0]*5, -d[2]*5]; navigator.vibrate?.([120, 60, 240]); setTimeout(() => { say1('Crushy: WHOA!'); }, 50); setTimeout(() => { say('Crushy: Okay… way too strong. Easy this time.'); talk('Okay. Way too strong. Easy this time.', 2); }, 2700); }
  if (GN.ammo === 0) setTimeout(gReload, 350); saveJ(); }
function gnTick(dt) { const r = R_, on = !!((r?.base || r?.gun) && J.act?.gun && S.foot && !CUT); GN.drawn = on ? 1 : 0;
  gUI.u.hidden = !on; gUI.x.hidden = !on || GN.aim < .5 || !!GN.zoom; gUI.s.hidden = !on || !GN.zoom || GN.aim < .9; gUI.c.hidden = !on || GN.hold < .15;
  if (!on) { GN.aim = 0; GN.aimOn = false; GN.zoom = 0; if (POSE.k) POSE.k = null; return; }
  GN.aim += ((GN.aimOn || GN.hold >= 0 ? 1 : 0)-GN.aim)*Math.min(1, dt*9); GN.kick *= Math.exp(-dt*7); GN.cool -= dt; GN.mk -= dt; if (GN.hold >= 0) GN.hold += dt; $('chg').firstChild.style.width = clampN(GN.hold/.6, 0, 1)*100+'%';
  if (GN.rel > 0) { GN.rel -= dt; if (GN.rel <= 0) { GN.ammo = GN.max; } } $('gAmmo').textContent = GN.rel > 0 ? 'Reloading…' : `⚡ ${GN.ammo}/${GN.max}`;
  for (const i of gUI.x.querySelectorAll('.x,.y')) i.style.opacity = GN.mk > 0 ? 1 : 0; gUI.x.style.transform = `scale(${1+GN.kick*.6})`;
  if (GN.down > 0) { GN.down -= dt; const u = 2.6-GN.down; if (u < .45 && GN.push) { guy.x += GN.push[0]*dt; guy.z += GN.push[1]*dt; } POSE.k = u < 1.3 ? 'stumble' : 'getup'; POSE.u = u < 1.3 ? u : u-1.3; guy.v = 0; if (GN.down <= 0) { GN.down = 0; POSE.k = null; GN.push = null; } }
  else if (GN.aim > .3) { POSE.k = 'flash'; POSE.u = 0; guy.yaw = S.look; if (guy.v > 1.6) guy.v = 1.6; } else POSE.k = null;
  for (const f of GN.fx) f.t += dt; GN.fx = GN.fx.filter(f => f.t < (f.big ? .35 : .16));
  for (const t of GN.tg || []) if (t.dead && t.vy !== undefined) { t.x += t.vx*dt; t.z += t.vz*dt; t.y = Math.max(t.k === 'tire' ? .4 : .1, t.y+t.vy*dt); t.vy -= 9*dt; t.vx *= .97; t.vz *= .97; t.spin += dt*8; }
  if (r?.base) rangeTick(dt); }
HOOK.tick.push(dt => { if (!R_) gnTick(dt); });
function gDraw() { if (GN.drawn && !CUT) { const H = handG(); if (H) { gfx.set({ uM: M.mul(H, M.mul(M.move(.06, -.02, 0), M.rotZ(-.15))), uGloss: .6 }); gfx.draw(gunM.g); gfx.set({ uEmit: 2.2, uTint: [.35, .85, 1], uTintK: 1 }); gfx.draw(gunM.l); gfx.set({ uEmit: 0, uTintK: 0 }); } } }
function gGlass(c) {
    if (GN.drawn && !CUT) { const H = handG(); if (H) { const o = V.add(M.pt(H, [.06+(-.04)*1, .04, 0]), [cx(), 0, cz()]); glowAt(c, o[0], o[1], o[2], .07, [1, .8, 1], .9); glowAt(c, o[0], o[1], o[2], .2, [.75, .3, 1], .5); } }
    for (const f of GN.fx) { const L = V.len(V.sub(f.b, f.a)), n = Math.max(4, Math.ceil(L/.35)), w = f.big ? .3 : .13, al = 1-f.t/(f.big ? .35 : .16); let pp = f.a; for (let i = 1; i <= n; i++) { const q = V.add(V.mix(f.a, f.b, i/n), i < n ? [(Math.random()-.5)*w*.8, (Math.random()-.5)*w*.8, (Math.random()-.5)*w*.8] : [0, 0, 0]); for (let j = 0; j < 2; j++) { const m = V.mix(pp, q, j/2); glowAt(c, m[0], m[1], m[2], w, [.75, .45, 1], al); glowAt(c, m[0], m[1], m[2], w*.35, [1, 1, 1], al); } pp = q; } glowAt(c, f.a[0], f.a[1], f.a[2], f.big ? 1 : .4, [.9, .6, 1], al); glowAt(c, f.b[0], f.b[1], f.b[2], f.big ? 1.6 : .6, [.8, .5, 1], al*.8); }
}
/* the range */
let RNG = null;
function rangeTick(dt) { const a = J.act; if (!a.gun || a.rngDone) return; if (!RNG) { RNG = { t: 0, on: 0 }; GN.tg = TGT(); }
  if (!RNG.on && Math.hypot(guy.x-LANE.x, guy.z-LANE.z) < 1.2) { RNG.on = 1; RNG.t = 0; GN.shots = 0; GN.hits = 0; GN.tg = TGT(); say('Range time. Knock everything down. Tap Aim, drag to look, tap Fire. Hold Fire for a charged shot.'); }
  if (!RNG.on) { goal('Try the gun: stand on the red mat at the range'); return; }
  RNG.t += dt; const left = GN.tg.filter(t => !t.dead).length; goal(`Range: ${GN.tg.length-left} of ${GN.tg.length} down · ${Math.floor(RNG.t)} s`, 1-left/GN.tg.length);
  if (!left && !RNG.end) { RNG.end = 1; const acc = GN.hits/Math.max(1, GN.shots), st = 1+(acc >= .5 ? 1 : 0)+(acc >= .75 && RNG.t < 60 ? 1 : 0); a.rngDone = 1; a.rngStars = Math.max(a.rngStars || 0, st); saveJ(); tone([523, 659, 784, 1047]);
    setTimeout(() => sheet('Range done', [['Okay', () => setTimeout(staticFilm, 1200), true]], `${'★'.repeat(st)}${'☆'.repeat(3-st)}\n\nTime: ${Math.round(RNG.t)} s\nShots: ${GN.shots}\nHit: ${Math.round(acc*100)}%\n\nThe gun listens a little better every hit.`), 900); } }
/* the workbench film: parts go on, the Spark gets jealous, the second orb flies across the bunker onto the gun by itself */
const BNF = { k: 0 }, OXY = () => [RACK.x-1.4, 1.6, RACK.z+3.4];
function benchFilm() { const has = k => (J.parts || []).includes(k), sn = {};
  film({ len: 17, cap: [[0, ''], [.3, 'Crushy: Okay. Let’s make something.'], [2.2, has('barrel') ? 'Crushy: Barrel… on.' : 'Crushy: This part… on.'], [4.4, has('scope') ? 'Crushy: Scope. Click.' : 'Crushy: And this. Click.'], [6.6, 'Crushy: Hey! Stop that!'], [8.8, 'Crushy: …Wait. What are you doing?'], [9.9, 'Crushy: Hey— hi. Hi?'], [11.2, 'Crushy: It went IN there? By itself?!'], [14.2, 'Crushy: Okay. That’s new.']],
    on(t, dt) { BNF.k = t; Object.assign(guy, { x: BENCH.x-.2, z: BENCH.z+1.15, yaw: -Math.PI/2, v: 0 }); POSE.k = 'ready'; POSE.u = t*.1;
      for (const [tt, f] of [[2.6, () => { zap(140, 90, .15, .12, 'square'); noiseHit(3000, 2, .12, .2); }], [3.2, () => zap(140, 90, .15, .12, 'square')], [4.8, () => zap(1800, 1400, .05, .1, 'square')], [5.6, () => zap(600, 900, .08, .08, 'square')], [6.6, () => { noiseHit(2400, 1.5, .2, .6); zap(80, 1500, .5, .12, 'sawtooth'); navigator.vibrate?.(150); }], [8.8, () => zap(140, 600, 2.2, .08, 'sine')], [10.8, () => { thud(); zap(60, 900, .9, .2, 'sawtooth'); navigator.vibrate?.([80, 40, 200]); }], [13.8, () => tone([392, 523, 659, 784])]]) if (t > tt && !sn[tt]) { sn[tt] = 1; if (au) f(); }
      if (t > 2.4 && t < 3.6 && Math.random() < dt*25) puff(BENCH.x+.2, 1.1, BENCH.z, [1, .7, .3], .5, .03, .4, (Math.random()-.5)*2, 1.5, (Math.random()-.5)*2, 1); },
    rcam(t) { const B = [BENCH.x-cx(), 1.08, BENCH.z-cz()]; if (t < 2) return [[B[0]-3.2, 2.2, B[2]+3.4], [B[0], 1.2, B[2]], .9]; if (t < 6.4) return [shk([B[0]-.55, 1.42, B[2]+.75], .002), [B[0]+.1, 1.06, B[2]], .7];
      if (t < 8.6) return [shk([B[0]-1.4, 1.7, B[2]+2], t < 7.4 ? .02 : .004), [B[0], 1.2, B[2]], .85]; if (t < 12.5) { const o = OXY(); const k = ease((t-8.6)/2.6); return [shk([B[0]-4.5, 2.4, B[2]+4.2], t > 10.7 && t < 11.3 ? .03 : .004), V.mix([o[0]-cx(), o[1], o[2]-cz()], [B[0], 1.2, B[2]], k), .95]; }
      return [[B[0]-.9, 1.6, B[2]+1.3], [B[0]+.1, 1.15, B[2]], .7]; },
    end() { POSE.k = null; BNF.k = 0; J.act.gun = 1; saveJ(); GN.ammo = GN.max; say('You built the Arc Pistol. The second orb sits on top, humming. You did not put it there. It chose to go.'); goal('Try the gun: stand on the red mat at the range'); } }); }
/* that night: lights flicker purple, the old TV fills with static, The Smile's grin fades in */
const SNIGHT = { k: 0 };
function staticFilm() { if (CUT) return; const sn = {};
  film({ len: 15, cap: [[0, ''], [1, 'Crushy: …Why are the lights doing that?'], [4.2, 'Crushy: The TV? It isn’t even plugged in.'], [8, 'The Smile: Cute toy.'], [11, 'The Smile: Keep collecting, little thief. I will take it all at the end.']],
    start() { SNIGHT.k = 1; },
    on(t, dt) { SNIGHT.k = t; Object.assign(guy, { x: TVP.x-1.2+Math.max(0, t-8)*-.18, z: TVP.z+2.4, yaw: -1.2, v: 0 }); POSE.k = t > 8.6 ? 'flash' : 'ready'; POSE.u = t*.1;
      if (t > 1 && !sn.a) { sn.a = 1; if (au) zap(60, 55, 3, .1, 'sine'); } if (t > 4 && !sn.b) { sn.b = 1; if (au) noiseHit(5000, .3, .5, 6); }
      if (t > 7.6 && !sn.c) { sn.c = 1; if (au) { zap(55, 40, 2.4, .35, 'sawtooth'); noiseHit(80, .6, .6, 2, 'lowpass'); } navigator.vibrate?.([300]); }
      $('qface').classList.toggle('on', t > 7.8 && t < 13.6); $('qface').classList.toggle('glitch', t > 7.8 && t < 13.6); },
    rcam(t) { const T = [TVP.x-cx(), 1.05, TVP.z-cz()]; if (t < 4) return [[T[0]-3.6, 2.1, T[2]+4], [T[0]-1.2, 1.3, T[2]+1.5], .95]; if (t < 7.8) { const k = ease((t-4)/3.8); return [shk([T[0]-1.6+k*.8, 1.4, T[2]+2.2-k*1.1], .002), [T[0], 1.05, T[2]], .8]; } return [shk([T[0]-2.4, 1.7, T[2]+3.6], .01), [T[0]-.6, 1.3, T[2]+1], .9]; },
    end() { $('qface').classList.remove('on', 'glitch'); POSE.k = null; SNIGHT.k = 0; J.act.smile1 = 1; J.act.p3 = 1; saveJ(); say('The screen goes black. Behind you, the ship piece hums. It is pointing somewhere. North, into the mountains.'); goal('Next: follow the signal to the first ship legs (coming soon)'); talk('He is watching. Fine. Let him watch.', 2); } }); }
/* the bunker: bench, range, TV, the gun in your hand, bolts and targets */
{ const b0 = baseRoom; baseRoom = () => { const r = b0(), a0 = r.action, g0 = r.glass, d0 = r.draw, s0 = r.solid, l0 = r.light, t0 = r.tick;
  r.tick = (dt, t) => { t0?.call(r, dt, t); gnTick(dt); };
  r.solid = (x, z, rr, y) => s0(x, z, rr, y) || Math.abs(x-BENCH.x) < 1.75+rr && Math.abs(z-BENCH.z) < .6+rr || Math.hypot(x-TVP.x, z-TVP.z) < .55+rr || x < -20.3+rr && z > 3.3 && z < 9.7 || [4.6, 6.5, 8.4].some(q => Math.abs(x+19.1) < .45+rr && Math.abs(z-q) < .45+rr);
  r.light = t => { const L = l0(t); if (!SNIGHT.k) return L; const u = SNIGHT.k, fl = u > 1 ? (Math.sin(u*23)*Math.sin(u*7.3) > .1 ? .25 : 1)*(u > 4 ? .45 : 1) : 1; return { ...L, sun: V.mul([.55, .35, .9], fl*.6), amb: V.mul([.25, .15, .4], fl*.7), bg: [.01, 0, .02] }; };
  r.action = () => { if (CUT) return a0.call(r); const a = J.act || {}; if (Math.hypot(guy.x-BENCH.x, guy.z-(BENCH.z+1)) < 2.4 && !a.gun) { if (a.rd >= 6 && a.orb2) return (J.parts || []).length ? ['Build something', benchFilm] : ['Workbench', () => say('You need parts first.')]; } return a0.call(r); };
  r.draw = (t, c) => { d0.call(r, t, c); const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .3, uEmit: 0, uTintK: 0 }); gfx.draw(benchM);
    const tvk = SNIGHT.k > 4 ? .8+.2*Math.random() : .08; gfx.set({ uM: O, uEmit: 1.8*tvk, uTint: SNIGHT.k > 7.8 ? [.85, .7, 1] : [.6, .65, .7], uTintK: 1 }); gfx.draw(tvL); gfx.set({ uEmit: 0, uTintK: 0 });
    for (const q of GN.tg || TGT()) { const T = M.mul(M.move(q.x-cx(), q.dead ? q.y-(q.k === 'can' ? .16 : 0) : q.k === 'can' ? q.y-.16 : q.k === 'tire' ? 0 : 0, q.z-cz()), q.dead ? M.rotZ(q.spin || 1.4) : M.id()); gfx.set({ uM: q.k === 'tire' ? M.mul(T, q.dead ? M.id() : M.move(0, .4, 0)) : T, uGloss: .4 }); gfx.draw(q.k === 'can' ? canM : q.k === 'tire' ? rTireM : swatM); }
    /* parts on the bench while building, then the gun */ const bf = BNF.k, B = [BENCH.x-cx(), 1.03, BENCH.z-cz()];
    if (bf > 0) { const has = k => (J.parts || []).includes(k); gfx.set({ uM: M.mul(M.move(B[0]+.1, B[1]+.15, B[2]), scaleM(2.2)), uGloss: .6 }); gfx.draw(gunM.g); if (bf > 13.5) { gfx.set({ uEmit: 2.4, uTint: [.35, .85, 1], uTintK: 1 }); gfx.draw(gunM.l); gfx.set({ uEmit: 0, uTintK: 0 }); }
      const bar = bf < 2.4 ? 0 : clampN((bf-2.4)/.8, 0, 1); if (has('barrel') || 1) { gfx.set({ uM: M.mul(M.move(B[0]+.9-bar*.25, B[1]+.08+(1-bar)*.15, B[2]+.3*(1-bar)), M.rotY(.3*(1-bar))), uGloss: .6 }); gfx.draw(partM[has('barrel') ? 'barrel' : 'battery']); }
      if (has('scope')) { const s = clampN((bf-4.6)/.5, 0, 1); gfx.set({ uM: M.move(B[0]-.6+s*.6, B[1]+.22+(1-s)*.1, B[2]+.25*(1-s)), uGloss: .6 }); gfx.draw(partM.scope); } }
    gDraw(); };
  r.glass = (t, c) => { g0.call(r, t, c); const bf = BNF.k;
    if (bf > 0) { const B = [BENCH.x+.1, 1.18, BENCH.z], o = OXY(), hd = [guy.x, 2.25, guy.z], G0 = [B[0]-.06*2.2, B[1]+.13, B[2]]; let q; if (bf < 8.8) q = o; else if (bf < 9.9) { const k = ease((bf-8.8)/1.1); q = V.add(V.mix(o, V.add(hd, [.7, 0, 0]), k), [0, Math.sin(k*3.14)*1.4, 0]); } else if (bf < 10.6) { const a = (bf-9.9)/.7*6.283; q = [hd[0]+Math.cos(a)*.7, hd[1]+.1*Math.sin(a*2), hd[2]+Math.sin(a)*.7]; } else { const k = ease(clampN((bf-10.6)/.4, 0, 1)); q = V.mix(V.add(hd, [.7, 0, 0]), G0, k); } const p = q;
      glowAt(c, q[0], q[1], q[2], .18, [1, .8, 1], .95); glowAt(c, q[0], q[1], q[2], .5, [.75, .3, 1], .7); if (bf > 8.8 && bf < 11) for (let i = 1; i < 8; i++) { const w = V.mix(hd, q, 1-i*.02); glowAt(c, w[0], w[1], w[2], .25-i*.02, [.75, .3, 1], .25); }
      if (bf > 6.4 && bf < 7.6) { const a = [guy.x+.3, 1.3, guy.z-.3]; let pp = a; for (let i = 1; i <= 8; i++) { const qq = V.add(V.mix(a, [B[0], 1.05, B[2]+.2], i/8), i < 8 ? [(Math.random()-.5)*.2, (Math.random()-.5)*.2, (Math.random()-.5)*.2] : [0, 0, 0]); glowAt(c, qq[0], qq[1], qq[2], .1, [.5, .9, 1], .95); pp = qq; } }
      if (bf > 10.9 && bf < 12) glowAt(c, B[0], B[1], B[2], 3*(12-bf), [.8, .4, 1], .5); }
    gGlass(c);
    if (J.act?.gun && !J.act.rngDone && !CUT) glowAt(c, LANE.x, .05, LANE.z, 1.1, [1, .3, .25], .3+.1*Math.sin(t*4));
    if (!J.act?.gun && J.act?.rd >= 6 && (J.parts || []).length) glowAt(c, BENCH.x, 1.3, BENCH.z, 1.2, [1, .8, .4], .18+.06*Math.sin(t*3)); };
  return r; }; }
