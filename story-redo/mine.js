/* PART 3 "The Signal", piece 1: Crushy's health and checkpoints, the old gold mine on the map, the mine (tunnels, rails,
   carts, darkness), the crawlers The Smile left there, gold (the Spark feeds on it), and the first two ship legs. */
/* ---------- health ---------- */
const CRH = { hp: 100, hit: 0, calm: 0, down: 0 };
const crUI = (() => { const st = document.createElement('style'); st.textContent = `#crhp{position:fixed;left:calc(14px + env(safe-area-inset-left));top:calc(64px + env(safe-area-inset-top));width:130px;height:12px;border-radius:7px;background:#0008;box-shadow:0 0 0 2px #fff3;z-index:30;pointer-events:none}#crhp b{display:block;height:100%;border-radius:7px;background:linear-gradient(90deg,#ff3b5c,#ffb03b)}#crhp i{position:absolute;left:0;top:15px;color:#fff;font:800 12px system-ui;font-style:normal;text-shadow:0 0 4px #000;white-space:nowrap}#hurt{position:fixed;inset:0;pointer-events:none;z-index:27;background:radial-gradient(circle,transparent 40%,rgba(255,0,30,.55));opacity:0;transition:opacity .15s}#crdown{position:fixed;inset:0;background:#000;opacity:0;pointer-events:none;z-index:40;transition:opacity .6s}`; document.head.append(st);
  const b = document.createElement('div'); b.id = 'crhp'; b.hidden = true; b.innerHTML = '<b></b><i></i>'; $('ui').append(b); const h = document.createElement('div'); h.id = 'hurt'; $('ui').append(h); const d = document.createElement('div'); d.id = 'crdown'; document.body.append(d); return { b, h, d }; })();
function crHurt(n) { if (CRH.down > 0 || CUT) return; CRH.hp = Math.max(0, CRH.hp-n); CRH.hit = .35; CRH.calm = 0; crUI.h.style.opacity = 1; setTimeout(() => crUI.h.style.opacity = 0, 160); navigator.vibrate?.(90); if (au) { zap(180, 70, .25, .12, 'sawtooth'); noiseHit(400, 1, .18, .3, 'lowpass'); } if (CRH.hp <= 0) crDown(); }
function crDown() { CRH.down = 3; POSE.k = 'stumble'; POSE.u = 0; crUI.d.style.opacity = 1; say('Crushy goes down…'); setTimeout(() => { R_?.respawn?.(); CRH.hp = 100; CRH.down = 0; POSE.k = null; crUI.d.style.opacity = 0; say('Back at the last checkpoint.'); }, 1800); }
function crTick(dt, show) { crUI.b.hidden = !show; if (!show) return; CRH.calm += dt; if (CRH.calm > 5 && CRH.hp < 100) CRH.hp = Math.min(100, CRH.hp+dt*4); crUI.b.firstChild.style.width = CRH.hp+'%'; crUI.b.lastChild.textContent = `Crushy ${Math.round(CRH.hp)}  ·  Gold ${J.gold || 0}`; if (CRH.down > 0) { CRH.down -= dt; POSE.k = 'stumble'; POSE.u = Math.min(1.2, (3-CRH.down)*.8); guy.v = 0; } }
/* ---------- the mine on the map ---------- */
const MNR = { f: null, find: 0 };
function minePlace() { const a = J.act.mine; if (a) { const p = llw(a.la, a.lo); if (Math.hypot(p[0]-me().x, p[1]-me().z) > 3200 || !world.ready(p[0], p[1])) return null; const f = { x: p[0], z: p[1], yaw: a.yaw, w: world }; f.y = world.land(f.x, f.z); return f; }
  const m = me(); for (let n = 0; n < 40; n++) { const r = 900+Math.random()*900, h = Math.random()*6.283, x = m.x+Math.cos(h)*r, z = m.z+Math.sin(h)*r; if (!world.ready(x, z) || world.lakeAt(x, z) || world.wallAt(x, z, 20)) continue; const R = world.nearestRoad(x, z, 300); if (!R) continue; const q = R.L.pts[R.i], d = Math.hypot(q[0]-x, q[1]-z); if (d < 25 || d > 200) continue; const yaw = Math.atan2(q[1]-z, q[0]-x); let lo = 1e9, hi = -1e9; for (let i = -8; i <= 8; i += 8) for (let k = -8; k <= 8; k += 8) { const p = facAt({ x, z, yaw }, [i, k]), y = world.land(...p); lo = Math.min(lo, y); hi = Math.max(hi, y); } if (hi-lo > 5) continue; const ll = world.ll(x, z); J.act.mine = { la: +ll[1].toFixed(5), lo: +ll[0].toFixed(5), yaw: +yaw.toFixed(3) }; saveJ(); const f = { x, z, yaw, w: world }; f.y = world.land(x, z); return f; } return null; }
const mineOut = (() => { const g = new Geo(), w = hex('#5a4129'), dk = hex('#18140f'), rk = hex('#5b5550');
  g.box(-1, 8, 0, 6, -9, 9, rk, false); g.box(-1.2, -.9, 0, 4.4, -2.4, -2, w, false); g.box(-1.2, -.9, 0, 4.4, 2, 2.4, w, false); g.box(-1.3, -.8, 4.2, 4.7, -2.8, 2.8, w, false); g.box(-1.05, -.95, 0, 4.2, -2, 2, dk, false);
  g.box(-1.4, -1.25, 3.1, 3.8, -1.4, 1.4, hex('#c8b48a'), false); for (const z of [-.6, .6]) g.box(-12, -1, .02, .1, z-.05, z+.05, hex('#6d6d70'), false); for (let x = -12; x < -1; x += .8) g.box(x, x+.25, 0, .06, -1, 1, w, false);
  g.box(-5, -3.4, 0, 1.2, -1, 1, hex('#4b4f55'), false); return gfx.mesh(g); })();
HOOK.tick.push(dt => { const a = J.act; if (!a?.p3 || a.p3 >= 3 || !S.ready || R_ || Y) return; MNR.find -= dt; if (!MNR.f || MNR.f.w !== world) { if (MNR.find > 0) return; MNR.find = 1; MNR.f = minePlace(); if (!MNR.f) return; }
  const f = MNR.f, d = Math.hypot(f.x-me().x, f.z-me().z); if (a.p3 === 1) goal(d > 60 ? `Follow the signal: the old gold mine · ${Math.round(d*3.28/50)*50} ft` : 'The mine. Go in.'); else if (a.p3 === 2) goal('Bring the legs home to the bunker'); });
HOOK.action.push(() => { const a = J.act, f = MNR.f; if (!f || a?.p3 !== 1 || R_ || CUT || !S.foot) return null; const p = facIn(f, guy.x, guy.z); return Math.hypot(p[0]+2.5, p[1]) < 3.5 ? ['Go into the mine', () => { enterRealm(goldMine()); }] : null; });
HOOK.draw.push(() => { const f = MNR.f; if (!f || !J.act?.p3 || R_ || Math.hypot(f.x-cx(), f.z-cz()) > 900) return; gfx.set({ uM: M.mul(M.move(f.x-cx(), f.y-.2, f.z-cz()), M.rotY(-f.yaw)), uGloss: .2, uEmit: 0, uTintK: 0 }); gfx.draw(mineOut); });
HOOK.glass.push((t, c) => { const f = MNR.f, a = J.act; if (!f || a?.p3 !== 1 || R_) return; SPC.inWorld(c, t, Q => { const d = Math.hypot(f.x-cx(), f.z-cz()); if (d > 120) { const p = facAt(f, [-1, 0]); for (let i = 0; i < 12; i++) Q.glow([p[0]-cx(), f.y+4+i*6, p[1]-cz()], 3.5, [.8, .5, 1], .22*(1-i/12)); } }); });
/* ---------- the mine inside: straight tunnels joined at right angles, then a big cavern ---------- */
const MPATH = [[0, 0], [30, 0], [30, 14], [70, 14], [70, -4], [100, -4]], CAV = { x: 112, z: -4, r: 13 };
const MGOLD = [[14, -1.75, 1.2], [30, 7, 1.4], [50, 15.75, 1.1], [70, 4, 1.3], [88, -5.75, 1.5]];
const MLEG = [{ x: 118, z: -14, a: -1.9 }, { x: 121, z: 6, a: 1.5 }];
const MCP = [[2, 0], [30, 2], [68, 14], [98, -4]];
const segDist = (x, z) => { let m = 1e9; for (let i = 0; i < MPATH.length-1; i++) { const [a, b] = [MPATH[i], MPATH[i+1]], dx = b[0]-a[0], dz = b[1]-a[1], L = dx*dx+dz*dz, t = clampN(((x-a[0])*dx+(z-a[1])*dz)/L, 0, 1), px = a[0]+dx*t, pz = a[1]+dz*t; m = Math.min(m, Math.max(Math.abs(x-px), Math.abs(z-pz))); } return m; };
const mineM = (() => { const g = new Geo(), l = new Geo(), rk = hex('#4a4540'), rk2 = hex('#3a3632'), w = hex('#5a4129'), rl = hex('#6d6d70'), gd = hex('#c8a227');
  for (let i = 0; i < MPATH.length-1; i++) { const [a, b] = [MPATH[i], MPATH[i+1]], x0 = Math.min(a[0], b[0])-2, x1 = Math.max(a[0], b[0])+2, z0 = Math.min(a[1], b[1])-2, z1 = Math.max(a[1], b[1])+2, alx = a[1] === b[1];
    g.box(x0, x1, -.1, 0, z0, z1, rk2, false); g.box(x0, x1, 3.4, 3.6, z0, z1, rk, false);
    if (alx) { g.box(x0, x1, 0, 3.4, z0-.3, z0, rk, false); g.box(x0, x1, 0, 3.4, z1, z1+.3, rk, false); for (let x = x0+2; x < x1-1; x += 4) { g.box(x, x+.22, 0, 3.3, z0, z0+.22, w, false); g.box(x, x+.22, 0, 3.3, z1-.22, z1, w, false); g.box(x, x+.22, 3.1, 3.35, z0, z1, w, false); } for (const o of [-.55, .55]) g.box(x0, x1, .02, .1, (z0+z1)/2+o-.04, (z0+z1)/2+o+.04, rl, false); for (let x = x0; x < x1; x += .7) g.box(x, x+.2, 0, .05, (z0+z1)/2-.8, (z0+z1)/2+.8, w, false); }
    else { g.box(x0-.3, x0, 0, 3.4, z0, z1, rk, false); g.box(x1, x1+.3, 0, 3.4, z0, z1, rk, false); for (let z = z0+2; z < z1-1; z += 4) { g.box(x0, x0+.22, 0, 3.3, z, z+.22, w, false); g.box(x1-.22, x1, 0, 3.3, z, z+.22, w, false); g.box(x0, x1, 3.1, 3.35, z, z+.22, w, false); } for (const o of [-.55, .55]) g.box((x0+x1)/2+o-.04, (x0+x1)/2+o+.04, .02, .1, z0, z1, rl, false); } }
  /* end caps and the cavern */ g.box(-2.3, -2, 0, 3.4, -2, 2, rk, false);
  { const c = CAV; g.box(c.x-c.r, c.x+c.r, -.1, 0, c.z-c.r, c.z+c.r, rk2, false); g.box(c.x-c.r, c.x+c.r, 9, 9.3, c.z-c.r, c.z+c.r, rk, false); g.box(c.x+c.r, c.x+c.r+.3, 0, 9, c.z-c.r, c.z+c.r, rk, false); g.box(c.x-c.r, c.x+c.r, 0, 9, c.z-c.r-.3, c.z-c.r, rk, false); g.box(c.x-c.r, c.x+c.r, 0, 9, c.z+c.r, c.z+c.r+.3, rk, false); g.box(c.x-c.r-.3, c.x-c.r, 0, 9, c.z-c.r, c.z-2, rk, false); g.box(c.x-c.r-.3, c.x-c.r, 0, 9, c.z+2, c.z+c.r, rk, false); g.box(c.x-c.r-.3, c.x-c.r, 3.4, 9, c.z-2, c.z+2, rk, false);
    for (let i = 0; i < 26; i++) { const a = i/26*6.283, rr = c.r-.5-Math.random()*2, x = c.x+Math.cos(a)*rr, z = c.z+Math.sin(a)*rr; if (x < c.x-c.r+2.5 && Math.abs(z-c.z) < 3) continue; const s = .6+Math.random()*1.4; g.box(x-s, x+s, 0, s*1.3, z-s, z+s, i%2 ? rk : rk2, false); } }
  /* carts */ for (const [x, z] of [[20, 0], [70, 6]]) { g.box(x-.8, x+.8, .25, 1.15, z-.55, z+.55, hex('#4b4f55'), false); g.box(x-.75, x+.75, .9, 1.05, z-.5, z+.5, hex('#2a2520'), false); }
  return { g: gfx.mesh(g) }; })();
/* a limb drawn between two points: a box along x, stretched */
const limbM = (() => { const g = new Geo(); g.box(0, 1, -.5, .5, -.5, .5, [1, 1, 1], false); return gfx.mesh(g); })();
function seg(a, b, r, col, em = 0) { const d = V.sub(b, a), L = V.len(d) || 1e-3, X = V.mul(d, 1/L), up = Math.abs(X[1]) > .9 ? [1, 0, 0] : [0, 1, 0], Z = V.norm(V.cross(X, up)), Y = V.cross(Z, X), o = V.sub(a, [cx(), 0, cz()]);
  gfx.set({ uM: [X[0]*L, X[1]*L, X[2]*L, 0, Y[0]*r, Y[1]*r, Y[2]*r, 0, Z[0]*r, Z[1]*r, Z[2]*r, 0, o[0], o[1], o[2], 1], uTint: col, uTintK: 1, uEmit: em, uGloss: .4 }); gfx.draw(limbM); }
/* ---------- crawlers ---------- */
let CRW2 = [];
const crawlSpawn = () => [[16, 0], [28, 9], [40, 14], [55, 14], [64, 14], [70, 4], [82, -4], [92, -4]].map(([x, z], i) => ({ x, z, y: 3.1, st: 'ceil', hp: 2, t: Math.random()*9, yaw: 0, atk: 0, dead: 0, i, home: [x, z] }));
function crawlTick(dt) { for (const c of CRW2) { c.t += dt; if (c.dead) { c.dead += dt; continue; } const dx = guy.x-c.x, dz = guy.z-c.z, d = Math.hypot(dx, dz);
    if (c.st === 'ceil') { c.x = c.home[0]+Math.sin(c.t*.7+c.i)*1.2; c.z = c.home[1]+Math.cos(c.t*.5+c.i)*.4; c.y = 3.15; if (d < 7 && CRH.down <= 0) { c.st = 'drop'; c.vy = 0; if (au) { zap(900, 200, .4, .08, 'sawtooth'); noiseHit(2000, 2, .1, .3); } } }
    else if (c.st === 'drop') { c.vy -= 14*dt; c.y += c.vy*dt; if (c.y <= 0) { c.y = 0; c.st = 'twist'; c.tw = 0; } }
    else if (c.st === 'twist') { c.tw += dt; c.yaw = Math.atan2(dz, dx); if (c.tw > .6) c.st = 'run'; }
    else if (c.st === 'run') { c.yaw = Math.atan2(dz, dx); const sp = 4.6; const nx = c.x+Math.cos(c.yaw)*sp*dt, nz = c.z+Math.sin(c.yaw)*sp*dt; if (!R_.solid(nx, nz, .3)) { c.x = nx; c.z = nz; } if (d < 1.3) { c.atk -= dt; if (c.atk <= 0) { c.atk = 1; c.lunge = .3; crHurt(15); } } if (d > 25) { c.st = 'ceil'; } }
    if (c.lunge > 0) c.lunge -= dt; } }
const crawlHit = c => (ch, d) => { c.hp -= ch ? 3 : 1; c.x -= d[0]*-.3; if (c.st === 'ceil') { c.st = 'drop'; c.vy = 0; } if (c.hp <= 0) { c.dead = .01; if (au) zap(600, 80, .5, .1, 'sawtooth'); for (let i = 0; i < 8; i++) puff(c.x, c.y+.3, c.z, [.5, 1, .6], .5, .05, .6, (Math.random()-.5)*3, Math.random()*2, (Math.random()-.5)*3, 1); } };
function crawlDraw(t) { const pale = [.78, .8, .74]; for (const c of CRW2) { const up = c.st === 'ceil' || (c.st === 'drop' && c.vy > -2), s = up ? -1 : 1, by = up ? c.y-.32 : c.y+.32+(c.lunge > 0 ? .15 : 0), cy = Math.cos(c.yaw), sy = Math.sin(c.yaw), f = [cy, 0, sy], rt = [-sy, 0, cy], dk = c.dead ? Math.min(1, c.dead*2) : 0, curl = dk*.5;
    const B = [c.x, by-s*curl*.2, c.z], H = V.add(B, V.add(V.mul(f, .5), [0, s*.08, 0])), T = V.add(B, V.mul(f, -.55)); seg(T, H, .22, pale); seg(H, V.add(H, V.mul(f, .22)), .17, pale);
    for (let i = 0; i < 4; i++) { const side = i%2 ? 1 : -1, fr2 = i < 2 ? .25 : -.3, ph = c.t*(c.st === 'run' ? 14 : 4)+i*1.6, sw = Math.sin(ph)*.18*(1-dk), root = V.add(B, V.add(V.mul(f, fr2), V.mul(rt, side*.12))), knee = V.add(root, V.add(V.mul(rt, side*(.45-curl*.3)), V.add(V.mul(f, sw+fr2*.4), [0, s*(.35-curl*.2), 0]))), foot = V.add(knee, V.add(V.mul(rt, side*(.15-curl*.1)), V.add(V.mul(f, sw*.6+(i < 2 ? .25 : -.1)), [0, -s*(up ? -(.5) : .62)*(1-curl), 0])));
      seg(root, knee, .06, pale); seg(knee, foot, .045, pale); } } gfx.set({ uTintK: 0, uEmit: 0 }); }
function crawlGlass(c) { for (const k of CRW2) { if (k.dead > .6) continue; const up = k.st === 'ceil' || (k.st === 'drop' && k.vy > -2), cy = Math.cos(k.yaw), sy = Math.sin(k.yaw), y = (up ? k.y-.32 : k.y+.32)+(up ? .08 : -.0), m = [k.x+cy*.74, y+(up ? -.08 : .08), k.z+sy*.74]; glowAt(c, m[0], m[1], m[2], .2, [.4, 1, .55], (k.dead ? .3 : .9)); glowAt(c, m[0], m[1], m[2], .7, [.3, 1, .5], k.dead ? .05 : .2); } }
/* ---------- the mine realm ---------- */
const MN = { cp: 0, legs: 0, gold: {}, film: 0, wave: 0, pull: -1 };
function goldMine() { Object.assign(MN, { cp: 0, legs: J.act.legsM || 0, film: 0, wave: 0, pull: -1 }); CRW2 = crawlSpawn(); CRH.hp = 100;
  const inCav = (x, z, r) => Math.hypot(x-CAV.x, z-CAV.z) < CAV.r-.6-r;
  return { at: [0, 0], yaw: 0, out: 'Climb out', gun: true, near: .08, get top() { return inCav(guy.x, guy.z, 0) ? 8.6 : 3.3; }, back: 3.4,
    solid: (x, z, r) => !(segDist(x, z) < 2-r || inCav(x, z, r) || x > CAV.x-CAV.r-1 && x < CAV.x-CAV.r+1 && Math.abs(z-CAV.z) < 2-r) || x < -1.7+r || MLEG.some(L => Math.hypot(x-L.x, z-L.z) < 1.6+r),
    light: t => { const cv = inCav(guy.x, guy.z, -2) ? 1 : 0; return { bg: [.004, .004, .006], sun: cv ? [.12, .2, .26] : [.05, .05, .06], amb: cv ? [.1, .14, .17] : [.045, .042, .04], gnd: [.02, .02, .02], lamp: 1.15, fog: cv ? [1/45, 4] : [1/22, 2] }; },
    targets: () => CRW2.filter(c => !c.dead).map(c => ({ x: c.x, y: c.st === 'ceil' ? c.y-.3 : c.y+.35, z: c.z, r: .5, hit: crawlHit(c) })),
    respawn() { const p = MCP[MN.cp]; Object.assign(guy, { x: p[0], z: p[1], y: 0, v: 0 }); for (const c of CRW2) if (!c.dead) { c.st = 'ceil'; c.x = c.home[0]; c.z = c.home[1]; c.y = 3.15; c.hp = 2; } },
    start() { say('The old gold mine. Dark, cold, and something is breathing in here.'); talk('Dark. Okay. Stay close to the light.', 2); goal('Find the ship legs. The signal is deeper in.'); },
    stop() { if (MN.legs >= 2) { J.act.p3 = 2; J.act.legs = Math.max(J.act.legs || 0, 2); saveJ(); setTimeout(() => { say('You climb out with two giant ship legs folded on your back.'); goal('Bring the legs home to the bunker'); }, 400); } },
    tick(dt, t) { roomFilm(dt); gnTick(dt); crTick(dt, true); if (!CUT) crawlTick(dt); for (let i = MN.cp+1; i < MCP.length; i++) if (Math.hypot(guy.x-MCP[i][0], guy.z-MCP[i][1]) < 3) { MN.cp = i; say('Checkpoint.'); }
      if (!J.act.p3gold && !CUT) { const n = Object.keys(MN.gold).length; } },
    action() { if (CUT || CRH.down > 0) return null; const x = guy.x, z = guy.z;
      for (const [i, g] of MGOLD.entries()) if (!(J.goldM || {})[i] && Math.hypot(x-g[0], z-g[1]) < 1.8) return ['Take the gold', () => goldTake(i)];
      for (const [i, L] of MLEG.entries()) if (MN.legs <= i && MN.legs === i && Math.hypot(x-L.x, z-L.z) < 3.2) return ['Pull the leg out', () => legFilm(i)];
      return null; },
    draw(t) { const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .15, uEmit: 0, uTintK: 0 }); gfx.draw(mineM.g); crawlDraw(t);
      for (const [i, g] of MGOLD.entries()) if (!(J.goldM || {})[i]) seg([g[0]-.15, g[2], g[1]], [g[0]+.15, g[2]+.08, g[1]], .12, [1, .8, .25], .8);
      for (const [i, L] of MLEG.entries()) { if (MN.legs > i && !(MN.pull === i)) continue; const k = MN.pull === i ? clampN(MN.film/3, 0, 1) : 0, ca = Math.cos(L.a), sa = Math.sin(L.a), base = [L.x, 0, L.z], top = [L.x+ca*.8, 4.8+k*1.2, L.z+sa*.8], tip = [L.x+ca*(3.2-k*1.5), 7.6-k*2, L.z+sa*(3.2-k*1.5)];
        seg(base, top, .55, [.09, .1, .12]); seg(top, tip, .4, [.09, .1, .12]); seg(V.add(base, [0, .5, 0]), V.add(top, [0, -.3, 0]), .58, [.35, .9, 1], 1.2*(.5+.5*Math.sin(t*3))); }
      gfx.set({ uTintK: 0, uEmit: 0 }); gDraw(); },
    glass(t, c) { crawlGlass(c); gGlass(c); for (const [i, g] of MGOLD.entries()) if (!(J.goldM || {})[i]) glowAt(c, g[0], g[2], g[1], .8, [1, .8, .3], .25+.1*Math.sin(t*3+i));
      for (const [i, L] of MLEG.entries()) if (MN.legs <= i) glowAt(c, L.x, 3, L.z, 2.5, [.35, .9, 1], .18+.06*Math.sin(t*2+i));
      if (MN.goldK > 0) { const g = MN.goldP; const k = 1-MN.goldK, q = V.mix(g, [guy.x, 1.3, guy.z], ease(k)); glowAt(c, q[0], q[1], q[2], .25, [1, .85, .3], .95); glowAt(c, guy.x, 1.3, guy.z, 1.2*k, [1, .7, .3], .5*k); } } }; }
/* gold: the Spark drinks it. The first time, Crushy sees a memory: a burning star cracking into three. */
function goldTake(i) { (J.goldM ||= {})[i] = 1; J.gold = (J.gold || 0)+1; saveJ(); const g = MGOLD[i]; MN.goldP = [g[0], g[2], g[1]]; MN.goldK = 1; const iv = setInterval(() => { MN.goldK -= .05; if (MN.goldK <= 0) { MN.goldK = 0; clearInterval(iv); } }, 50); tone([784, 988, 1175]);
  if (!J.act.goldK) { J.act.goldK = 1; saveJ(); film({ len: 7, cap: [[0, ''], [.4, 'Crushy: Hey— it… ate it?'], [2.6, '…a burning star… cracking into three pieces…'], [5, 'Crushy: Gold. It wants gold.']], start() { $('white')?.classList.add('ripple'); },
    on(t) { Object.assign(guy, { v: 0 }); if (t > 2.4 && t < 4.8) { const k = Math.sin((t-2.4)/2.4*Math.PI); crUI.h.style.background = `radial-gradient(circle, rgba(255,200,80,${.5*k}), rgba(255,120,40,${.25*k}) 30%, transparent 60%)`; crUI.h.style.opacity = 1; } else { crUI.h.style.opacity = 0; } },
    rcam(t) { const c = Math.cos(guy.yaw), s = Math.sin(guy.yaw); return [[-c*2.1-s*.9, guy.y+1.9, -s*2.1+c*.9], [c*.8, guy.y+1.3, s*.8], .9]; },
    end() { crUI.h.style.background = ''; crUI.h.style.opacity = 0; say('The Spark is stronger with gold. Find more, here and out in the world.'); } }); }
  else say(`Gold: ${J.gold}. The Spark hums happily.`); }
/* pulling a leg out of the rock */
function legFilm(i) { MN.pull = i; MN.film = 0; const L = MLEG[i];
  film({ len: 7, cap: [[0, ''], [.3, i ? 'Crushy: The other one. Come on…' : 'Crushy: That’s my ship. That’s a LEG of my ship.'], [3.2, ''], [4.4, i ? 'Crushy: Two. That’s two of eight.' : 'Crushy: Got you.']],
    on(t, dt) { MN.film = t; Object.assign(guy, { x: L.x-Math.cos(L.a)*2.2, z: L.z-Math.sin(L.a)*2.2, yaw: L.a, v: 0 }); POSE.k = t < 3.4 ? 'ready' : null; POSE.u = t*.2; if (t > .8 && t < 3.2 && Math.random() < dt*20) puff(L.x+(Math.random()-.5)*2, .4+Math.random()*3, L.z+(Math.random()-.5)*2, [.5, .45, .4], .9, .5, 1.6, (Math.random()-.5)*2, 1, (Math.random()-.5)*2, 1); if (t > .8 && !this.z) { this.z = 1; if (au) { noiseHit(80, .5, .8, 3, 'lowpass'); zap(50, 40, 2.4, .25, 'sawtooth'); } navigator.vibrate?.([200, 80, 300]); } },
    rcam(t) { const k = ease(t/7); return [shk([L.x-Math.cos(L.a)*7+Math.sin(L.a)*3-cx(), 2.2+k*1.5, L.z-Math.sin(L.a)*7-Math.cos(L.a)*3-cz()], t > .8 && t < 3.2 ? .05 : .004), [L.x-cx(), 2.8, L.z-cz()], .95]; },
    end() { POSE.k = null; MN.pull = -1; MN.legs = i+1; J.act.legsM = MN.legs; saveJ(); tone([392, 523, 659, 784]);
      if (MN.legs === 1) { say('The ground shakes. Things are moving in the ceiling of the cavern.'); goal('Get the second leg'); for (let k = 0; k < 4; k++) { const a = k/4*6.283; CRW2.push({ x: CAV.x+Math.cos(a)*7, z: CAV.z+Math.sin(a)*7, y: 8.4, st: 'drop', vy: 0, hp: 2, t: 0, yaw: 0, atk: 0, dead: 0, i: 20+k, home: [CAV.x, CAV.z] }); } }
      else { say('Two legs. Folded and heavy and humming. Now get out.'); goal('Get out of the mine (Climb out)'); } } }); }
/* the bunker: the ship skeleton in the big circle gets its legs */
{ const b0 = baseRoom; baseRoom = () => { const r = b0(), d0 = r.draw, g0 = r.glass, s0 = r.start, t0 = r.tick;
  r.start = () => { s0.call(r); if (J.act?.p3 === 2) { J.act.p3 = 3; saveJ(); setTimeout(() => { say('The two legs click onto the ship frame in the circle. Two of eight. The frame hums.'); talk('Two of eight. Keep going.', 2); goal('Next: the frozen lake, legs 3 and 4 (coming soon)'); tone([523, 659, 784, 1047]); }, 900); } };
  r.tick = (dt, t) => { t0?.call(r, dt, t); crTick(dt, false); };
  r.draw = (t, c) => { d0.call(r, t, c); const n = Math.min(8, J.act?.legs || 0); if (!n && !J.act?.p3) return; const C = [9, 0, 0]; seg([C[0]-1.4, 1.6, -1], [C[0]+1.4, 1.6, 1], .9, [.12, .13, .15]); for (let i = 0; i < 8; i++) { const a = i/8*6.283+.39, has = i < n, r0 = [C[0]+Math.cos(a)*1.2, 1.6, Math.sin(a)*1.2], k1 = [C[0]+Math.cos(a)*2.6, 2.6, Math.sin(a)*2.6], k2 = [C[0]+Math.cos(a)*3.2, 0, Math.sin(a)*3.2]; if (has) { seg(r0, k1, .3, [.09, .1, .12]); seg(k1, k2, .22, [.09, .1, .12]); seg(V.add(r0, [0, .05, 0]), k1, .32, [.35, .9, 1], .6); } else seg(r0, V.mix(r0, k1, .3), .08, [.3, .32, .35]); } gfx.set({ uTintK: 0, uEmit: 0 }); };
  return r; }; }
