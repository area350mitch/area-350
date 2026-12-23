/* PART 6 "The Last Two": Agent Crane calls on the truck radio, the radar station on a peak shows two blips,
   leg 7 rides a freight train (drive alongside and jump aboard), leg 8 is plugged into a dam (The Smile snatches it),
   then The Smile's nest: a boss fight with him in person, take leg 8 back, and the ship frame wakes up at eight of eight.
   Picked Dec 23: all four places. The truck never takes damage. */
const P6 = { f: {}, find: {}, tr: null, news: 0, dr: [] };
/* ---------- the bunker ---------- */
{ const b0 = baseRoom; baseRoom = () => { const r = b0(), a0 = r.action, s0 = r.start, g0 = r.glass;
  r.action = () => { const a = J.act || {}; if (!CUT && a.p5 === 3 && !a.p6 && Math.hypot(guy.x-9, guy.z) < 5) return ['Listen to the ship frame', () => { a.p6 = 1; saveJ(); tone([330, 392, 494, 587, 659]); say('The frame is quiet this time. Only static. Then your truck radio crackles, out in the garage.'); talk('Someone is calling the truck. Nobody calls the truck.', 2); goal('Get in the truck and drive. Listen to the radio'); }];
    if (!CUT && a.p6 >= 7 && Math.hypot(guy.x-9, guy.z) < 5) return ['Look at the ship', () => say('All eight legs. The frame hums and glows. It is waiting for something.')]; return a0.call(r); };
  r.start = () => { s0.call(r); if (J.act?.p6 === 6) { J.act.p6 = 7; J.act.legs = 8; saveJ();
    setTimeout(() => { say('Legs seven and eight click on. The frame shudders, and light runs down every leg. Eight of eight.'); talk('She is awake. My ship is awake.', 3); tone([523, 659, 784, 1047, 1319]); if (au) noiseHit(60, .5, 1.2, 3, 'lowpass'); }, 900);
    setTimeout(() => { if (!R_) return; radioHiss(); $('qface')?.classList.add('on', 'glitch'); say('The Smile, in the static: “Finally. Now bring it to me.”'); setTimeout(() => { $('qface')?.classList.remove('on', 'glitch'); radioHiss(); goal('Walk to the ship and charge it'); talk('Not a chance.', 2); }, 3000); }, 5200); } };
  r.glass = (t, c) => { g0?.call(r, t, c); if (!(J.act?.p6 >= 7)) return; const k = .6+.4*Math.sin(t*2.2); glowAt(c, 9, 1.8, 0, 3.6, [.35, .9, 1], .18*k); for (let i = 0; i < 8; i++) { const a2 = i/8*6.283+.39; glowAt(c, 9+Math.cos(a2)*2.6, 2.6, Math.sin(a2)*2.6, .5, [.4, .95, 1], .5*k); } };
  return r; }; }
/* ---------- places on the map ---------- */
function p6Place(key, rMin, rMax, flat, high) { const a = (J.act.p6p ||= {})[key]; if (a) { const p = llw(a.la, a.lo); if (Math.hypot(p[0]-me().x, p[1]-me().z) > 4000 || !world.ready(p[0], p[1])) return null; const f = { x: p[0], z: p[1], yaw: a.yaw, w: world }; f.y = world.land(f.x, f.z); return f; }
  const m = me(); let best = null; for (let n = 0; n < 60; n++) { const r = rMin+Math.random()*(rMax-rMin), h = Math.random()*6.283, x = m.x+Math.cos(h)*r, z = m.z+Math.sin(h)*r; if (!world.ready(x, z) || world.lakeAt(x, z) || world.wallAt(x, z, flat)) continue; const R = world.nearestRoad(x, z, 400); if (!R) continue; const q = R.L.pts[R.i], d = Math.hypot(q[0]-x, q[1]-z); if (d < flat+8 || d > 260) continue; const yaw = Math.atan2(q[1]-z, q[0]-x);
    let lo = 1e9, hi = -1e9; for (let i = -flat; i <= flat; i += flat/2) for (let k = -flat; k <= flat; k += flat/2) { const p = facAt({ x, z, yaw }, [i, k]), y = world.land(...p); if (world.lakeAt(...p)) { lo = -1e9; break; } lo = Math.min(lo, y); hi = Math.max(hi, y); } if (hi-lo > (n < 40 ? 5 : 8)) continue;
    const c = { x, z, yaw, y: world.land(x, z), R }; if (!high) { best = c; break; } if (!best || c.y > best.y) best = c; }
  if (!best) return null; const ll = world.ll(best.x, best.z); J.act.p6p[key] = { la: +ll[1].toFixed(5), lo: +ll[0].toFixed(5), yaw: +best.yaw.toFixed(3) };
  if (key === 'train') { const R = best.R, p = R.L.pts, i = Math.max(0, Math.min(R.i, p.length-2)), j = i+1, ta = p[j] ? Math.atan2(p[j][1]-p[i][1], p[j][0]-p[i][0]) : NaN; J.act.p6p.train.ta = +(isFinite(ta) ? ta : best.yaw+1.5708).toFixed(3); }
  saveJ(); const f = { x: best.x, z: best.z, yaw: best.yaw, w: world }; f.y = best.y; return f; }
const P6K = { 2: 'radar', 3: 'train', 4: 'dam', 5: 'nest' }, P6N = { radar: 'the radar station on the peak', train: 'the freight train', dam: 'the dam', nest: "The Smile's nest" };
function p6Get(key) { const f = P6.f[key]; if (f && f.w === world) return f; P6.find[key] = (P6.find[key] || 0)-1; if (P6.find[key] > 0) return null; P6.find[key] = 20; const n = p6Place(key, key === 'radar' ? 1100 : 800, key === 'radar' ? 2400 : 1900, key === 'dam' ? 38 : key === 'train' ? 12 : 22, key === 'radar'); if (n) { P6.f[key] = n; if (key === 'train') trainInit(n); } return n; }
/* ---------- the main tick ---------- */
HOOK.tick.push(dt => { const a = J.act; if (!a || !S.ready || R_ || Y) return; if (a.p5 === 3 && !a.p6) { if (!CUT) goal('Go to your bunker and listen to the ship frame'); return; } if (a.p6 === 6 && !CUT) goal('Take the legs home to your bunker'); if (!a.p6 || a.p6 >= 6) return;
  if (a.p6 === 1) { if (CUT) return; if (!S.foot && Math.abs(car.v) > 5 && !P6.news) { P6.news = 1; radioHiss(); const L = ['Radio: …is this thing on? This is Agent Crane. Do not hang up.', 'Radio: They are moving the last two tonight. Two of your… legs. I cannot stop them.', 'Radio: You can. Start at the old radar station on the peak. It sees everything that moves.', 'Crushy: …Is he helping me? Or is this a trap?']; L.forEach((l, i) => setTimeout(() => { say1(l); if (i < 3) radioHiss(); if (i === 3) { a.p6 = 2; saveJ(); } }, 400+i*3800)); } return; }
  if (a.p6 === 3) trainTick(dt); if (a.p6 === 4 || a.p6 === 5 || a.p6 === 2 || a.p6 === 3) { const k = P6K[a.p6], f = p6Get(k); if (!f || CUT) return; const m = me(), tg = k === 'train' && P6.tr ? trainCrate() : [f.x, f.z], d = Math.hypot(tg[0]-m.x, tg[1]-m.z);
    if (k === 'train') goal(d > 60 ? `Catch the freight train · ${Math.round(d*3.28/50)*50} ft` : S.foot ? 'Get in your truck and drive next to the crates' : 'Drive right next to the crate car, then JUMP', d > 60 ? null : clampN(1-d/60, 0, 1));
    else goal(d > 50 ? `Go to ${P6N[k]} · ${Math.round(d*3.28/50)*50} ft` : { radar: 'Walk to the door of the radar building', dam: 'Climb the stairs up the dam', nest: 'Go into the nest. Get your leg back' }[k]);
    if (k === 'radar' && d < 260 && !P6.wind) { P6.wind = 1; talk('Cold up here. Windy. The domes are still turning.', 2); } if (k === 'nest' && d < 200 && !P6.nestS) { P6.nestS = 1; talk('That smell. That is him. He is in there.', 2); } } });
/* ---------- the radar station ---------- */
const radarM = (() => { const g = new Geo(), l = new Geo(), sn = hex('#e6ebf0'), cn = hex('#7a7d82'), wh = hex('#f1f3f6'), dk = hex('#2a2d33'), mt = hex('#4a4f57');
  g.box(-14, 14, -.6, .4, -11, 11, cn, false);
  for (const [x, z, r] of [[-6, -3, 5.2], [6, 4, 4.4]]) { g.cyl([x, 1.9, z], r*.8, r*.8, 3, 'y', hex('#8a8d92'), 20, false); const v0 = g.v.length; lathe(g, Array.from({ length: 9 }, (_, i) => { const a = i/8*Math.PI/2; return [Math.cos(a)*r+.001, 3.4+Math.sin(a)*r]; }), 20, wh); for (let i = v0; i < g.v.length; i += 9) { g.v[i] += x; g.v[i+2] += z; } }
  g.box(4, 10, 0, 3.4, -10, -4, hex('#5a5e65'), false); g.box(3.8, 10.2, 3.4, 3.7, -10.2, -3.8, dk, false); g.box(10.02, 10.08, 0, 2.2, -7.6, -6.4, dk, false); l.box(10.1, 10.14, 1.2, 1.9, -5.6, -4.6, [1, .85, .5], false);
  g.cyl([-11, 8, 7], .14, .1, 16, 'y', mt, 6, false); l.box(-11.3, -10.7, 15.9, 16.4, 6.7, 7.3, [1, .1, .1], false);
  for (let i = 0; i < 10; i++) { const a = i/10*6.283, x = Math.cos(a)*17, z = Math.sin(a)*15; g.box(x-1.5, x+1.5, -.5, .6+Math.random(), z-1.2, z+1.2, i%3 ? sn : hex('#55585e'), false); }
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
HOOK.action.push(() => { const a = J.act, f = P6.f.radar; if (!f || f.w !== world || a?.p6 !== 2 || R_ || CUT || !S.foot) return null; const p = facIn(f, guy.x, guy.z); return Math.hypot(p[0]-11, p[1]+7) < 3 ? ['Read the radar screens', radarFilm] : null; });
function radarFilm() { const f = P6.f.radar, W = q => facAt(f, q);
  film({ len: 13, X: f.x, Z: f.z, clear: 22, cap: [[0, 'Inside: old green screens, still running.'], [3, 'Crushy: Two blips. Two of my legs.'], [6, 'Crushy: One is moving fast, on a rail line. A train.'], [9.4, 'Crushy: The other is sitting on a dam. Something is pulling power through it.']],
    start() { zap(220, 880, 1.2, .08, 'sine'); },
    on(t) { if (au && Math.floor(t*1.2) !== this.k) { this.k = Math.floor(t*1.2); zap(1300, 1300, .06, .05, 'sine'); } },
    cam(t) { const q = (p, h) => [p[0]-cx(), f.y+h, p[1]-cz()], k = ease(t/13); return [q(W([24-k*6, 10-k*4]), 9-k*3), q(W([0, 0]), 3.5), .85]; },
    glass(t, c) { SPC.inWorld(c, t, Q => { const p = W([10.2, -7]); Q.glow([p[0]-cx(), f.y+1.6, p[1]-cz()], 1.6, [.3, 1, .45], .5+.3*Math.sin(t*6)); }); },
    end() { J.act.p6 = 3; saveJ(); tone([392, 523, 659]); say('Leg seven is on a freight train. Catch it.'); } }); }
/* ---------- the freight train: a loco and three cars running back and forth on a straight track ---------- */
const TRL = 560, trainM = (() => { const lo = new Geo(), fc = new Geo(), bx = new Geo(), l = new Geo(), bl = hex('#1d3a7a'), dk = hex('#26272b'), wd = hex('#6a5432'), rd = hex('#7a2b22');
  lo.box(-8, 8, 1, 5, -1.55, 1.55, bl, false); lo.box(4, 8, 5, 6.8, -1.55, 1.55, bl, false); lo.box(-8.2, 8.2, .5, 1, -1.6, 1.6, dk, false); for (const x of [-5.5, -3.5, 3.5, 5.5]) lo.cyl([x, .55, 0], .55, .55, 3.3, 'z', dk, 12, false); l.box(8.05, 8.12, 3.2, 3.9, -.6, .6, [1, .95, .75], false);
  fc.box(-7, 7, .9, 1.4, -1.5, 1.5, dk, false); for (const x of [-5, 5]) fc.cyl([x, .55, 0], .55, .55, 3.2, 'z', dk, 12, false); fc.box(-5.5, 5.5, 1.4, 4.2, -1.3, 1.3, wd, false); for (const x of [-4, 0, 4]) fc.box(x-.08, x+.08, 1.4, 4.25, -1.33, 1.33, hex('#3b2a1a'), false);
  bx.box(-7, 7, .9, 4.6, -1.5, 1.5, rd, false); for (const x of [-5, 5]) bx.cyl([x, .55, 0], .55, .55, 3.2, 'z', dk, 12, false);
  return { lo: gfx.mesh(lo), fc: gfx.mesh(fc), bx: gfx.mesh(bx), l: gfx.mesh(l) }; })();
const trackM = (() => { const g = new Geo(), bd = hex('#4b4036'), st = hex('#9a9a9a'), tie = hex('#3b2f25'); for (let x = -TRL/2; x < TRL/2; x += 20) { g.box(x, x+20, -.2, .12, -2.2, 2.2, bd, false); for (const z of [-.75, .75]) g.box(x, x+20, .12, .3, z-.06, z+.06, st, false); for (let k = 0; k < 20; k += 1.2) g.box(x+k, x+k+.35, .1, .16, -1.3, 1.3, tie, false); } return gfx.mesh(g); })();
function trainInit(f) { const a = J.act.p6p.train, ta = a?.ta ?? f.yaw+1.5708; P6.tr = { x: f.x, z: f.z, a: ta, u: -TRL/2+40, dir: 1, v: 11, near: 0 }; }
const trainAt = u => { const T = P6.tr; return [T.x+Math.cos(T.a)*u, T.z+Math.sin(T.a)*u]; };
const trainCrate = () => trainAt(P6.tr.u-17);
function trainTick(dt) { const T = P6.tr; if (!T || CUT) return; T.u += T.dir*T.v*dt; if (T.u > TRL/2-12) T.dir = -1; if (T.u < -TRL/2+60) T.dir = 1; if (au && Math.random() < dt*.25) zap(320, 300, 1.2, .05, 'sawtooth');
  const c = trainCrate(); T.near = !S.foot && Math.hypot(car.x-c[0], car.z-c[1]) < 9 && Math.abs(car.v) > 3 ? T.near+dt : Math.max(0, T.near-dt*2); }
HOOK.action.push(() => { const a = J.act, T = P6.tr; if (!T || a?.p6 !== 3 || R_ || CUT || S.foot) return null; return T.near > .6 ? ['Jump aboard!', trainFilm] : null; });
function trainFilm() { const T = P6.tr, sn = {};
  film({ len: 10, cap: [[0, 'Crushy: Hold the wheel steady… NOW.'], [2.6, 'He leaps onto the flatcar.'], [5, 'Crushy: Straps… straps… GOT IT.'], [7.4, 'He throws leg seven into the camper and dives back to the wheel.']],
    on(t, dt) { T.u += T.dir*T.v*dt; const c = trainCrate(), r = T.a+(T.dir > 0 ? 0 : Math.PI); car.x = c[0]+Math.cos(r+1.5708)*5; car.z = c[1]+Math.sin(r+1.5708)*5; car.yaw = r; car.v = T.v; car.y = world.ground(car.x, car.z, car.y); if (t > 2.6 && !sn.j) { sn.j = 1; if (au) noiseHit(600, 1, .3, .6); } if (t > 5 && !sn.c) { sn.c = 1; if (au) zap(80, 1600, .5, .2, 'sawtooth'); for (let k = 0; k < 10; k++) puff(c[0], world.land(...c)+3, c[1], [.7, .6, .45], .8, .15, 1, (Math.random()-.5)*4, 1+Math.random()*2, (Math.random()-.5)*4, 1); } },
    cam(t) { const c = trainCrate(), r = T.a+(T.dir > 0 ? 0 : Math.PI), y = world.land(...c), e = [c[0]+Math.cos(r+1.5708)*16-Math.cos(r)*10-cx(), y+6+Math.sin(t*.4)*1.5, c[1]+Math.sin(r+1.5708)*16-Math.sin(r)*10-cz()]; return [e, [c[0]-cx(), y+2.5, c[1]-cz()], .9]; },
    glass(t, c) { if (t > 5.4) return; const p = trainCrate(); SPC.inWorld(c, t, Q => Q.glow([p[0]-cx(), world.land(...p)+3, p[1]-cz()], 2.4, [.35, .9, 1], .35)); },
    end() { J.act.p6 = 4; J.act.leg7 = 1; saveJ(); tone([392, 523, 659, 784]); say('Leg seven, in the camper. Seven of eight. The other blip is on a dam.'); talk('Seven. One more.', 2); } }); }
/* ---------- the dam from outside: +x points at the road; the lake sits behind ---------- */
const damM = (() => { const g = new Geo(), l = new Geo(), cn = hex('#b8b4aa'), cn2 = hex('#a19d93'), rk = hex('#6b6258'), wt = hex('#1d3550'), dk = hex('#2a2c30');
  g.box(-3, 3, 0, 26, -36, 36, cn, false); g.box(-3.4, 3.4, 26, 27, -36, 36, cn2, false); for (let z = -34; z <= 34; z += 4) g.box(3, 3.3, 0, 25, z-.6, z+.6, cn2, false);
  g.box(-80, -3, 0, 22, -36, 36, wt, false); for (const z of [-44, 44]) g.box(-80, 24, 0, 34, z-8, z+8, rk, false);
  g.box(3, 16, 0, 8, -12, 12, hex('#8a8680'), false); for (let i = 0; i < 5; i++) l.box(16.02, 16.06, 4, 6.4, -10+i*4.6, -8+i*4.6, [1, .85, .5], false);
  g.box(3, 7, 0, 26, 28, 33, cn2, false); g.box(7.02, 7.08, 0, 2.3, 29.8, 31.2, dk, false); l.box(7.1, 7.14, 2.5, 2.7, 30.1, 30.9, [1, .9, .6], false);
  for (const z of [-30, -10, 10, 30]) { g.cyl([0, 29, z], .12, .1, 4, 'y', hex('#555'), 6, false); l.box(-.3, .3, 30.8, 31.1, z-.3, z+.3, [1, .95, .8], false); }
  for (const z of [-22, 22]) { g.cyl([22, 11, z], .3, .3, 22, 'y', hex('#6c6c6c'), 6, false); g.box(21.8, 22.2, 21.4, 21.8, z-4, z+4, hex('#6c6c6c'), false); }
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
HOOK.action.push(() => { const a = J.act, f = P6.f.dam; if (!f || f.w !== world || a?.p6 !== 4 || R_ || CUT || !S.foot) return null; const p = facIn(f, guy.x, guy.z); return Math.hypot(p[0]-8, p[1]-30.5) < 3 ? ['Climb up the dam', () => { white(1); setTimeout(() => { enterRealm(damTop()); white(0); }, 350); }] : null; });
/* ---------- the Smile's nest from outside ---------- */
const nestM = (() => { const g = new Geo(), rk = hex('#3a3934'), rk2 = hex('#2c2b27'), sp = hex('#16181a'); g.cyl([-14, 9, 0], 16, 6, 18, 'y', rk, 9, false); g.cyl([-20, 6, 14], 10, 4, 12, 'y', rk2, 7, false); g.cyl([-18, 7, -14], 11, 3, 14, 'y', rk2, 7, false);
  g.box(0, 3, 0, 8, -5, 5, rk, false); g.box(2.9, 3.1, 0, 6, -3.2, 3.2, hex('#040605'), false);
  for (let i = 0; i < 26; i++) { const a = Math.PI+.5+i/26*5.28, r = 17+((i*7)%8), h = 2+((i*5)%6); g.cyl([-14+Math.cos(a)*r, h/2, Math.sin(a)*r], .3+((i*3)%5)*.1, 0, h, 'y', sp, 5, false); }
  return gfx.mesh(g); })();
HOOK.action.push(() => { const a = J.act, f = P6.f.nest; if (!f || f.w !== world || a?.p6 !== 5 || R_ || CUT || !S.foot) return null; const p = facIn(f, guy.x, guy.z); return Math.hypot(p[0]-5, p[1]) < 4 ? ['Go into the nest', () => { white(1); setTimeout(() => { enterRealm(nestIn()); white(0); }, 350); }] : null; });
/* ---------- drawing the places ---------- */
HOOK.draw.push((t, seen) => { const a = J.act; if (!a?.p6 || R_) return; const put = (f, m, em) => { if (!f || f.w !== world || Math.hypot(f.x-cx(), f.z-cz()) > 1500 || !seen(f.x, f.y+8, f.z, 50)) return; const T = M.mul(M.move(f.x-cx(), f.y-.2, f.z-cz()), M.rotY(-f.yaw)); gfx.set({ uM: T, uGloss: .3, uEmit: 0, uTintK: 0 }); gfx.draw(m.g || m); if (m.l) { gfx.set({ uEmit: em ?? 3, uGloss: 0 }); gfx.draw(m.l); gfx.set({ uEmit: 0 }); } };
  if (a.p6 >= 2) put(P6.f.radar, radarM); if (a.p6 >= 4) put(P6.f.dam, damM, a.p6 === 4 ? 3 : .2); if (a.p6 >= 5) put(P6.f.nest, nestM);
  const T = P6.tr; if (a.p6 === 3 && T && P6.f.train?.w === world) { const lay = (u, m, rr) => { const p = trainAt(u); if (Math.hypot(p[0]-cx(), p[1]-cz()) > 1500) return; gfx.set({ uM: M.mul(M.move(p[0]-cx(), world.land(...p), p[1]-cz()), M.rotY(-rr)), uGloss: .35, uEmit: 0, uTintK: 0 }); gfx.draw(m); };
    const mid = trainAt(0); if (Math.hypot(mid[0]-cx(), mid[1]-cz()) < 1500) for (let u = -TRL/2+10; u < TRL/2; u += 20) { const p = trainAt(u); gfx.set({ uM: M.mul(M.move(p[0]-cx(), world.land(...p), p[1]-cz()), M.rotY(-T.a)), uGloss: .2, uEmit: 0, uTintK: 0 }); gfx.draw(trackM); }
    const rr = T.a; lay(T.u, trainM.lo, rr); gfx.set({ uEmit: 3 }); gfx.draw(trainM.l); gfx.set({ uEmit: 0 }); lay(T.u-17, trainM.fc, rr); lay(T.u-32, trainM.bx, rr); lay(T.u-47, trainM.bx, rr); } });
HOOK.glass.push((t, c) => { const a = J.act; if (!a?.p6 || a.p6 >= 6 || a.p6 < 2 || CUT || R_) return; const k = P6K[a.p6], f = P6.f[k]; if (!f || f.w !== world) return; const m = me(); SPC.inWorld(c, t, Q => {
  const tg = k === 'train' && P6.tr ? trainCrate() : [f.x, f.z], d = Math.hypot(tg[0]-m.x, tg[1]-m.z), gy = world.land(...tg); if (d > 150) for (let i = 0; i < 14; i++) Q.glow([tg[0]-cx(), gy+i*14, tg[1]-cz()], 9+i*.6, k === 'nest' ? [.3, 1, .55] : [.75, .45, 1], .05*(1-i/14)*(.7+.3*Math.sin(t*2)));
  if (k === 'train' && P6.tr) { const p = trainCrate(); Q.glow([p[0]-cx(), gy+3.2, p[1]-cz()], 2.6, [.35, .9, 1], .3); const h = trainAt(P6.tr.u+8); Q.glow([h[0]-cx(), world.land(...h)+3.5, h[1]-cz()], 1.2, [1, .95, .8], 1, 9); }
  if (k === 'radar') { const p = facAt(f, [-11, 7]); Q.glow([p[0]-cx(), f.y+16, p[1]-cz()], .5, [1, .1, .1], Math.sin(t*3) > 0 ? 1 : .2, 9); }
  if (k === 'nest') { const p = facAt(f, [3.5, 0]); Q.glow([p[0]-cx(), f.y+3, p[1]-cz()], 6, [.25, 1, .5], .25+.1*Math.sin(t*1.7)); } }); });
XL.push(() => { const a = J.act; if (!a?.p6 || a.p6 >= 6 || R_) return []; const L = [], T = P6.tr; if (a.p6 === 3 && T) { const h = trainAt(T.u+14); L.push([h[0], h[1], world.land(...h)+3, 26, [1.5, 1.45, 1.3], 2.2]); }
  const f = P6.f.nest; if (a.p6 === 5 && f && f.w === world) { const p = facAt(f, [7, 0]); L.push([p[0], p[1], f.y+3, 18, [.4, 1.4, .7], 2]); } return L; });
/* you cannot walk or drive through the dam, the lake, the radar platform or the nest rock */
{ const blk = (x, z, pad) => { for (const [k, test] of [['dam', p => p[0] > -80-pad && p[0] < 3+pad && Math.abs(p[1]) < 52+pad || p[0] < 16+pad && Math.abs(p[1]) < 12+pad && p[0] > 0 || p[0] < 7+pad && p[1] > 28-pad && p[1] < 33+pad && p[0] > 0 || p[0] < 24+pad && Math.abs(p[1]) > 36-pad && Math.abs(p[1]) < 52+pad], ['radar', p => Math.hypot(p[0]+6, p[1]+3) < 5+pad || Math.hypot(p[0]-6, p[1]-4) < 4.2+pad || p[0] > 4-pad && p[0] < 10+pad && p[1] > -10-pad && p[1] < -4+pad], ['nest', p => Math.hypot(p[0]+14, p[1]) < 16+pad || p[0] > -pad && p[0] < 3+pad && Math.abs(p[1]) < 5+pad]]) { const f = P6.f[k]; if (!f || f.w !== world || !(J.act?.p6 >= ({ dam: 4, radar: 2, nest: 5 })[k])) continue; if (test(facIn(f, x, z))) return true; } return false; };
  const w0 = walk; walk = dt => { const x = guy.x, z = guy.z; w0(dt); if (HOOK.realm || !J.act?.p6) return; if (blk(guy.x, guy.z, .3)) { guy.x = x; guy.z = z; } };
  const d0 = drive; drive = dt => { const x = car.x, z = car.z; d0(dt); if (HOOK.realm || CUT || !J.act?.p6) return; if (blk(car.x, car.z, 2.5)) { car.x = x; car.z = z; car.v *= -.2; } }; }
{ const c0 = HOOK.clr; HOOK.clr = () => { const q = c0?.(); if (q) return q; const a = J.act; if (!a?.p6 || a.p6 >= 6 || HOOK.realm) return null; const k = P6K[a.p6], f = P6.f[k]; if (!f || f.w !== world || k === 'train' || Math.hypot(f.x-cx(), f.z-cz()) > 450) return null; return [...facAt(f, { dam: [-24, 0], radar: [0, 0], nest: [-10, 0] }[k]), { dam: 60, radar: 22, nest: 32 }[k]]; }; }

/* ---------- drones (the same kind as in the hangar), for the dam top ---------- */
function droneDraw(t, list) { for (const q of list) { if (q.dead > 1.2) continue; const dy = q.dead ? -Math.min(q.y-.25, q.dead*q.dead*6) : Math.sin(q.t*3)*.08, y = q.y+dy, c = Math.cos(q.yaw), s = Math.sin(q.yaw);
  seg([q.x-c*.35, y, q.z-s*.35], [q.x+c*.35, y, q.z+s*.35], .22, [.16, .17, .19]); for (const k of [0, 1, 2, 3]) { const a = k*1.5708+.785, ax = q.x+Math.cos(a+q.yaw)*.55, az = q.z+Math.sin(a+q.yaw)*.55; seg([q.x, y+.05, q.z], [ax, y+.08, az], .05, [.2, .21, .23]); const sp = q.dead ? 0 : t*40+k; seg([ax-Math.cos(sp)*.25, y+.14, az-Math.sin(sp)*.25], [ax+Math.cos(sp)*.25, y+.14, az+Math.sin(sp)*.25], .02, [.6, .62, .65]); } } }
function droneGlass(c, list) { for (const q of list) { if (q.dead) continue; const red = q.st === 'alert' ? [1, .15, .1] : [1, .35, .25], g = droneBeam(q); glowAt(c, q.x+Math.cos(q.yaw)*.4, q.y-.05, q.z+Math.sin(q.yaw)*.4, .12, red, 1); for (let k = 1; k <= 8; k++) { const u = k/8; glowAt(c, q.x+(g[0]-q.x)*u, q.y*(1-u)+.05, q.z+(g[1]-q.z)*u, .25+u*.9, red, .07); } glowAt(c, g[0], .06, g[1], 1.6, red, q.st === 'alert' ? .35 : .22); if (q.flash > 0) glowAt(c, q.x, q.y-.2, q.z, .5, [1, .9, .5], q.flash*3); } }
const droneTargets = list => list.filter(q => !q.dead).map(q => ({ x: q.x, y: q.y, z: q.z, r: .7, hit: (ch) => { q.hp -= ch ? 3 : 1; q.st = 'alert'; if (au) zap(900, 200, .2, .08, 'square'); if (q.hp <= 0) { q.dead = .01; if (au) { zap(500, 50, .6, .12, 'sawtooth'); noiseHit(300, 1, .3, .8, 'lowpass'); } for (let k = 0; k < 10; k++) puff(q.x, q.y, q.z, [1, .6, .3], .8, .1, .8, (Math.random()-.5)*4, Math.random()*2, (Math.random()-.5)*4, 1); say(list.every(d => d.dead) ? 'All the drones are down.' : 'Drone down.'); } } }));
/* ---------- on top of the dam: a long road, lamps, drones, and leg 8 plugged in with thick cables ---------- */
const DM = { pow: 1, legGone: 0 }, DLEG = { x: 18, z: 0 };
const damTopM = (() => { const g = new Geo(), l = new Geo(), cn = hex('#b0aca2'), cn2 = hex('#99958c'), as = hex('#3a3b3e'), wt = hex('#16304a'), rl = hex('#8a8f96');
  g.box(-34, 34, -.3, 0, -3, 3, as, false); for (let x = -34; x < 34; x += 3) g.box(x, x+1.4, .001, .01, -.08, .08, hex('#d8c85a'), false);
  for (const z of [-3.2, 3.2]) { g.box(-34, 34, 0, 1.1, z-.2, z+.2, cn, false); }
  g.box(-34, 34, -30, -.3, 3.4, 9, cn2, false); g.box(-34, 34, -4.2, -4, -60, -3.4, wt, false); for (const x of [-36, 36]) g.box(x-2, x+2, -30, 8, -60, 30, hex('#6b6258'), false);
  for (const x of [-24, -8, 8, 24]) { g.cyl([x, 2.6, 3], .1, .08, 5.2, 'y', rl, 6, false); g.box(x-.1, x+.1, 5.1, 5.2, 2.2, 3.1, rl, false); l.box(x-.3, x+.3, 4.95, 5.05, 2.1, 2.5, [1, 1, 1], false); }
  /* the plug: a steel box with fat cables into the dam */ g.box(DLEG.x-1.2, DLEG.x+1.2, 0, 1.4, 1.2, 2.8, hex('#4a4f57'), false); for (let i = 0; i < 4; i++) g.box(DLEG.x-1+i*.6, DLEG.x-.8+i*.6, -.3, .3, 2.8, 3.6, hex('#111214'), false);
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
function damTop() { Object.assign(DM, { pow: 1, legGone: 0 }); P6.dr = [[[-20, -1.5], [-4, -1.5]], [[0, 1.5], [14, 1.5]], [[22, -1.5], [30, 1]]].map((r, i) => ({ r, n: 1, x: r[0][0], z: r[0][1], y: 4, yaw: 0, hp: 3, st: 'patrol', t: i, fire: 0, dead: 0, i, sus: 0, ph: i*1.9 })); CRH.hp = 100;
  return { at: [-30, 0], yaw: 0, out: 'Climb down', gun: true, near: .08, top: 7, back: 4.4,
    solid: (x, z, r) => x < -33+r || x > 33-r || Math.abs(z) > 2.9-r || x > DLEG.x-1.4-r && x < DLEG.x+1.4+r && z > 1-r || !DM.legGone && x > DLEG.x-4.5-r && x < DLEG.x+4.5+r && Math.abs(z) < .7+r,
    light: t => DM.pow ? { bg: [.03, .05, .1], sun: [.35, .4, .55], amb: [.2, .22, .3], gnd: [.1, .12, .16], lamp: .8, fog: [1/120, 8] } : { bg: [.01, .015, .03], sun: [.12, .15, .25], amb: [.07, .08, .12], gnd: [.04, .05, .07], lamp: 1.1, fog: [1/90, 6] },
    targets: () => droneTargets(P6.dr),
    respawn() { Object.assign(guy, { x: -30, z: 0, y: 0, v: 0 }); for (const q of P6.dr) if (!q.dead) { q.st = 'patrol'; q.sus = 0; q.x = q.r[0][0]; q.z = q.r[0][1]; q.n = 1; } },
    start() { say('On top of the dam. Wind, the hum of power lines, and red drones over the road.'); talk('There. My leg, plugged in like a battery.', 2); goal(DM.legGone ? 'Climb down' : 'Get to the leg and unplug it'); },
    stop() { HIN.dr = []; },
    tick(dt, t) { roomFilm(dt); gnTick(dt); crTick(dt, true); if (!CUT) { const hd = HIN.dr; HIN.dr = P6.dr; try { droneTick(dt); } finally { HIN.dr = hd; } } },
    action() { if (CUT || CRH.down > 0 || DM.legGone || J.act.p6 !== 4) return null; return Math.hypot(guy.x-DLEG.x, guy.z-(-1.4)) < 3.6 || Math.hypot(guy.x-DLEG.x, guy.z) < 4.5 ? ['Unplug the leg', damFilm] : null; },
    draw(t) { const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .3, uEmit: 0, uTintK: 0 }); gfx.draw(damTopM.g); gfx.set({ uM: O, uEmit: DM.pow ? 2.2 : .05, uTint: [1, .95, .85], uTintK: 1, uGloss: 0 }); gfx.draw(damTopM.l); gfx.set({ uEmit: 0, uTintK: 0 });
      if (!DM.legGone) { const a = [DLEG.x-4, .5, 0], b = [DLEG.x+.4, .9, .3], e = [DLEG.x+4, .6, -.2]; seg(a, b, .45, [.09, .1, .12]); seg(b, e, .35, [.09, .1, .12]); seg(V.add(a, [0, .1, 0]), b, .47, [.35, .9, 1], DM.pow ? .9 : .3); for (let i = 0; i < 3; i++) seg([DLEG.x-2+i*1.5, .6, .2], [DLEG.x-1.4+i*1.2, .7, 1.4], .08, [.08, .08, .09]); }
      droneDraw(t, P6.dr); gfx.set({ uTintK: 0, uEmit: 0 }); gDraw(); },
    glass(t, c) { gGlass(c); if (DM.pow) for (const x of [-24, -8, 8, 24]) glowAt(c, x, 4.9, 2.3, 2.2, [1, .93, .8], .14); if (!DM.legGone) { glowAt(c, DLEG.x, 1, 0, 2.6, [.35, .9, 1], .22+.08*Math.sin(t*4)); if (DM.pow) for (let i = 0; i < 6; i++) { const u = (t*1.5+i/6)%1; glowAt(c, DLEG.x-1+u*.4, .7, 1.4+u*2, .25, [.5, .9, 1], .5); } } droneGlass(c, P6.dr); } }; }
function damFilm() { const sn = {};
  film({ len: 15, cap: [[0, 'Crushy: Okay. Pull, and do not get zapped…'], [2.4, 'The whole dam goes dark.'], [5.2, ''], [6.4, 'The Smile: Thank you, little thief.'], [9.6, 'Something reaches out of the dark, wrapped in green light, and takes leg eight.'], [12.6, 'Crushy: NO! Come back here!']],
    start() { if (au) zap(1600, 80, .6, .2, 'sawtooth'); },
    on(t, dt) { Object.assign(guy, { x: DLEG.x-1.6, z: -1.9, yaw: .6, v: 0 }); POSE.k = t < 2 ? 'ready' : null; if (t > 2.4 && !sn.d) { sn.d = 1; DM.pow = 0; if (au) { noiseHit(80, .6, .8, 2.4, 'lowpass'); zap(220, 40, 1.4, .2, 'sawtooth'); } navigator.vibrate?.([200, 80, 200]); } $('qface')?.classList.toggle('on', t > 6.2 && t < 9.4); $('qface')?.classList.toggle('glitch', t > 6.2 && t < 9.4); if (t > 6.4 && !sn.r) { sn.r = 1; radioHiss(); } if (t > 10.4 && !sn.g) { sn.g = 1; DM.legGone = 1; if (au) zap(120, 1800, .7, .2, 'sine'); for (let k = 0; k < 24; k++) puff(DLEG.x, 1, 0, [.3, 1, .5], .9, .2, 1.4, (Math.random()-.5)*5, Math.random()*4, (Math.random()-.5)*5, 1); } },
    rcam(t) { return [shk([DLEG.x-9-cx(), 3.2+t*.1, -5.5-cz()], t > 2.4 && t < 3.4 ? .05 : t > 10.2 && t < 11.2 ? .05 : .004), [DLEG.x-cx(), 1, -cz()], .95]; },
    end() { $('qface')?.classList.remove('on', 'glitch'); POSE.k = null; J.act.p6 = 5; saveJ(); say('He took it. Follow the green light to his nest.'); goal('Climb down. Follow The Smile to his nest'); talk('You want it? Come and keep it.', 2); } }); }
/* ---------- The Smile's nest: a round cave of black spikes, crawlers, and him ---------- */
const NR = 21, NSP = Array.from({ length: 34 }, (_, i) => { const a = i/34*6.283+Math.sin(i*7)*.1, r = 9+((i*37)%11); return [Math.cos(a)*r, Math.sin(a)*r, 2+((i*53)%7), .3+((i*13)%5)*.1]; }).filter(([x, z]) => !(x < -13 && Math.abs(z) < 4));
const nestInM = (() => { const g = new Geo(), rk = hex('#2c2b27'), rk2 = hex('#23221f'), sp = hex('#121416'), gn = hex('#1d3a22');
  lathe(g, Array.from({ length: 12 }, (_, i) => { const a = (11-i)/11*Math.PI/2; return [Math.cos(a)*NR+.001, Math.sin(a)*12]; }), 36, (i, k) => (i+k)%3 ? rk : rk2);
  g.box(-NR, NR, -.1, 0, -NR, NR, gn, false); g.box(-NR-4, -NR+1, 0, 4, -2.5, 2.5, rk, false);
  for (const [x, z, h, r] of NSP) g.cyl([x, h/2, z], r, 0, h, 'y', sp, 5, false);
  for (let i = 0; i < 12; i++) { const a = i/12*6.283; g.cyl([Math.cos(a)*(NR-1.5), 10, Math.sin(a)*(NR-1.5)], .5, 0, 5, 'y', sp, 5, false); }
  return gfx.mesh(g); })();
const SM = { x: 10, z: 0, hp: 40, st: 'wait', t: 0, bl: [], blink: 0, call: 0, down: 0, gone: 0, leg: 0 };
function nestIn() { Object.assign(SM, { x: 10, z: 0, hp: 40, st: J.act.smileDown ? 'gone' : 'wait', t: 0, bl: [], blink: 0, call: 0, down: 0, gone: J.act.smileDown ? 1 : 0 }); CRW2 = [[-6, 8], [-4, -9], [5, 10], [6, -10], [12, 6]].map(([x, z], i) => ({ x, z, y: 3.15, st: 'ceil', hp: 2, t: Math.random()*9, yaw: 0, atk: 0, dead: 0, i, home: [x, z] })); CRH.hp = 100;
  const nsol = (x, z, r) => Math.hypot(x, z) > NR-1-r && !(x < -NR+3 && Math.abs(z) < 2-r) || x < -NR-3+r || NSP.some(([sx, sz, h, sr]) => Math.hypot(x-sx, z-sz) < sr+.25+r);
  return { at: [-NR+.5, 0], yaw: 0, out: 'Leave the nest', gun: true, near: .08, top: 9, back: 4.4,
    solid: nsol,
    light: t => ({ bg: [.005, .012, .008], sun: [.12, .3, .16], amb: [.08, .16, .1], gnd: [.04, .08, .05], lamp: 1, fog: [1/45, 4] }),
    targets: () => [...CRW2.filter(c => !c.dead).map(c => ({ x: c.x, y: c.st === 'ceil' ? c.y-.3 : c.y+.35, z: c.z, r: .5, hit: crawlHit(c) })), ...(SM.st === 'fight' && SM.blink <= 0 ? [{ x: SM.x, y: 2.2, z: SM.z, r: 1.2, hit: (ch) => smHit(ch ? 3 : 1) }] : [])],
    respawn() { Object.assign(guy, { x: -NR+1.5, z: 0, y: 0, v: 0 }); for (const c of CRW2) if (!c.dead) { c.st = 'ceil'; c.x = c.home[0]; c.z = c.home[1]; c.y = 3.15; c.hp = 2; } SM.bl = []; if (SM.st === 'fight') SM.hp = Math.max(SM.hp, 20); },
    start() { if (J.act.smileDown) { say('The nest is quiet now. Your leg is still in the middle.'); goal(J.act.leg8 ? 'Leave the nest' : 'Take your leg back'); return; } say('Green light, black spikes, and something breathing all around you.'); talk('I know you are in here.', 2); goal('Walk to the middle of the nest'); },
    stop() { if (J.act.leg8 && J.act.p6 === 5) { J.act.p6 = 6; saveJ(); setTimeout(() => { if (R_ || CUT) return; say('The Spark pulls hard. Home. Now.'); white(1); setTimeout(() => { enterRealm(baseRoom()); white(0); }, 450); }, 700); } },
    tick(dt, t) { roomFilm(dt); gnTick(dt); crTick(dt, true); if (!CUT) { crawlTick(dt); smTick(dt); } },
    action() { if (CUT || CRH.down > 0) return null; if (SM.st === 'gone' && !J.act.leg8 && Math.hypot(guy.x, guy.z) < 4) return ['Take your leg back', () => { J.act.leg8 = 1; saveJ(); tone([392, 523, 659, 784, 1047]); say('Leg eight. Eight of eight. Now get out.'); talk('Mine. All of it. Mine.', 2); goal('Leave the nest'); }]; return null; },
    draw(t) { const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .25, uEmit: 0, uTintK: 0 }); gfx.draw(nestInM); crawlDraw(t);
      if (!J.act.leg8 && (SM.st === 'gone' || SM.st === 'down')) { const a = [-3.5, .4, .5], b = [.4, .8, .2], e = [3.6, .5, -.3]; seg(a, b, .45, [.09, .1, .12]); seg(b, e, .35, [.09, .1, .12]); seg(V.add(a, [0, .1, 0]), b, .47, [.35, .9, 1], .8); }
      if (SM.st !== 'gone' && SM.st !== 'wait' && SM.blink <= 0) smDraw(t); gfx.set({ uTintK: 0, uEmit: 0 }); gDraw(); },
    glass(t, c) { crawlGlass(c); gGlass(c); for (const [x, z, h] of NSP) if ((x*7+z) % 3 < 1) glowAt(c, x, h*.3, z, .6, [.3, 1, .5], .15+.08*Math.sin(t*2+x));
      glowAt(c, 0, 6, 0, 9, [.2, .9, .45], .06); if (SM.st !== 'gone' && SM.st !== 'wait' && SM.blink <= 0) smGlass(c, t); for (const b of SM.bl) { glowAt(c, b.x, b.y, b.z, .35, [.4, 1, .55], 1); glowAt(c, b.x, b.y, b.z, 1.1, [.3, 1, .5], .3); }
      if (!J.act.leg8 && (SM.st === 'gone' || SM.st === 'down')) glowAt(c, 0, 1, 0, 2.8, [.35, .9, 1], .25+.08*Math.sin(t*2)); } }; }
/* him: tall, thin, too many joints, a grin of teal light too wide for his face */
function smDraw(t) { const x = SM.x, z = SM.z, yaw = Math.atan2(guy.z-z, guy.x-x), c = Math.cos(yaw), s = Math.sin(yaw), sw = Math.sin(t*1.6)*.12, dk = [.07, .075, .08], down = SM.st === 'down' ? clampN(SM.t/1.5, 0, 1) : 0, h = 3.4*(1-down*.55);
  const hip = [x, h*.45, z], neck = [x+c*.15*(1+down), h*.88, z+s*.15*(1+down)], head = [x+c*.4*(1+down), h, z+s*.4*(1+down)];
  seg(hip, neck, .32, dk); seg(neck, head, .34, dk); for (const sd of [-1, 1]) { const sh = [x-s*.35*sd, h*.84, z+c*.35*sd], el = V.add(sh, [c*.5-s*.4*sd, -.7+sw*sd, s*.5+c*.4*sd]), hd = V.add(el, [c*.9, -.5-sw*sd, s*.9]); seg(sh, el, .1, dk); seg(el, hd, .08, dk); for (let k = -1; k <= 1; k++) seg(hd, V.add(hd, [c*.5-s*.12*k, -.2, s*.5+c*.12*k]), .025, dk);
    const hp = [x-s*.18*sd, h*.45, z+c*.18*sd], kn = V.add(hp, [c*.25*sd*sw, -h*.22, s*.25*sd*sw]), ft = [x-s*.25*sd+c*sw*sd*.4, 0, z+c*.25*sd+s*sw*sd*.4]; seg(hp, kn, .12, dk); seg(kn, ft, .1, dk); } }
function smGlass(c, t) { const x = SM.x, z = SM.z, yaw = Math.atan2(guy.z-z, guy.x-x), cc = Math.cos(yaw), s = Math.sin(yaw), down = SM.st === 'down' ? clampN(SM.t/1.5, 0, 1) : 0, h = 3.4*(1-down*.55), hd = [x+cc*.62*(1+down), h-.05, z+s*.62*(1+down)];
  for (let i = -6; i <= 6; i++) { const u = i/6, p = V.add(hd, [-s*u*.42, -.1-.12*(1-u*u), cc*u*.42]); glowAt(c, p[0], p[1], p[2], .07, [.2, 1, .85], .95); }
  for (const sd of [-1, 1]) glowAt(c, hd[0]-s*.16*sd, hd[1]+.14, hd[2]+cc*.16*sd, .06, [.3, 1, .9], 1); glowAt(c, hd[0], hd[1], hd[2], 1.4, [.2, 1, .8], .12); }
function smTick(dt) { SM.t += dt; const dx = guy.x-SM.x, dz = guy.z-SM.z, d = Math.hypot(dx, dz);
  if (SM.st === 'wait') { if (Math.hypot(guy.x, guy.z) < 9 && CRH.down <= 0) smIntro(); return; }
  if (SM.st === 'fight') { if (SM.blink > 0) { SM.blink -= dt; if (SM.blink <= 0) { const a = Math.random()*6.283, r = 6+Math.random()*7; SM.x = Math.cos(a)*r; SM.z = Math.sin(a)*r; if (au) zap(200, 1400, .3, .1, 'sine'); } }
    else { SM.call -= dt; if (SM.t > 2.8) { SM.t = 0; const tx = guy.x, tz = guy.z, l = Math.hypot(tx-SM.x, tz-SM.z) || 1; SM.bl.push({ x: SM.x, y: 2.6, z: SM.z, vx: (tx-SM.x)/l*11, vz: (tz-SM.z)/l*11, vy: (1.2-2.6)/l*11, life: 3 }); if (au) zap(700, 180, .35, .1, 'sawtooth'); }
      if (Math.random() < dt*.18) { SM.blink = .7; if (au) noiseHit(2500, 1.5, .2, .3); } if (d < 2.2 && Math.random() < dt*1.5) crHurt(12); } }
  if (SM.st === 'down') { if (SM.t > 4) { SM.st = 'gone'; SM.gone = 1; } }
  for (const b of SM.bl) { b.x += b.vx*dt; b.z += b.vz*dt; b.y = Math.max(.3, b.y+b.vy*dt); b.life -= dt; if (Math.hypot(b.x-guy.x, b.z-guy.z) < .9 && b.y < 2.4) { b.life = 0; crHurt(12); for (let k = 0; k < 6; k++) puff(b.x, b.y, b.z, [.3, 1, .5], .8, .08, .5, (Math.random()-.5)*3, Math.random()*2, (Math.random()-.5)*3, 1); } if (Math.hypot(b.x, b.z) > NR) b.life = 0; }
  SM.bl = SM.bl.filter(b => b.life > 0); }
function smIntro() { SM.st = 'intro'; film({ len: 9, cap: [[0, 'The spikes part. He unfolds from the dark, taller than the truck.'], [3, 'The Smile: You came all this way for one little leg.'], [6.2, 'Crushy: Give it back. Now.']],
  start() { if (au) { noiseHit(60, .5, 1, 3, 'lowpass'); zap(50, 40, 3, .25, 'sawtooth'); } },
  on(t) { guy.v = 0; $('qface')?.classList.toggle('on', t > 3 && t < 5.8); $('qface')?.classList.toggle('glitch', t > 3 && t < 5.8); },
  rcam(t) { const k = ease(t/9); return [[SM.x-7-cx(), 1.4+k*1.5, -4+k*2-cz()], [SM.x-cx(), 2.6, SM.z-cz()], .9]; },
  end() { $('qface')?.classList.remove('on', 'glitch'); SM.st = 'fight'; SM.t = 0; goal('Beat The Smile', 1); talk('Light him up!', 2); for (const c of CRW2) if (!c.dead) c.st = 'drop', c.vy = 0; } }); }
function smHit(n) { if (SM.st !== 'fight') return; SM.hp -= n; goal('Beat The Smile', clampN(SM.hp/40, 0, 1)); if (au) zap(300, 90, .25, .12, 'sawtooth'); if (SM.hp <= 0) return smDown();
  if (SM.hp <= 25 && !SM.c1 || SM.hp <= 12 && !SM.c2) { if (SM.hp <= 12) SM.c2 = 1; else SM.c1 = 1; say('He shrieks. More crawlers drop from the roof.'); for (let k = 0; k < 3; k++) { const a = Math.random()*6.283; CRW2.push({ x: Math.cos(a)*7, z: Math.sin(a)*7, y: 8, st: 'drop', vy: 0, hp: 2, t: 0, yaw: 0, atk: 0, dead: 0, i: 40+CRW2.length, home: [Math.cos(a)*7, Math.sin(a)*7] }); } } }
function smDown() { SM.st = 'down'; SM.t = 0; SM.bl = []; J.act.smileDown = 1; saveJ(); if (au) { zap(900, 40, 1.6, .25, 'sawtooth'); noiseHit(150, .6, .8, 2.2, 'lowpass'); } for (let k = 0; k < 30; k++) puff(SM.x, 2, SM.z, [.3, 1, .55], .9, .25, 1.8, (Math.random()-.5)*6, Math.random()*4, (Math.random()-.5)*6, 1);
  say('He folds up, laughing, and melts into green smoke. Leg eight drops to the floor.'); radioHiss(); setTimeout(() => { if (R_) say('The Smile, from everywhere: “Keep it. For now. You will bring me the whole ship.”'); }, 2600); goal('Take your leg back'); for (const c of CRW2) if (!c.dead) c.dead = .01; }
