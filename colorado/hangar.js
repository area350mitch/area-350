/* PART 5 "The Hangar": the ship frame points to a Cold War arch hangar on the map. Watch the two guards and the two
   cameras, find the small door at the back, get past the sentry drones inside, cut legs 5 and 6 out of their crates,
   meet Agent Crane face to face (he does not shoot), lose the helicopter, and the Spark opens a ring home.
   Picked Dec 22: hangar H1 (Cold War arch hangar). The truck never takes damage. */
/* ---------- the bunker: the frame points to the hangar; legs 5 and 6 click on ---------- */
{ const b0 = baseRoom; baseRoom = () => { const r = b0(), a0 = r.action, s0 = r.start;
  r.action = () => { const a = J.act || {}; if (!CUT && a.p4 === 3 && !a.p5 && Math.hypot(guy.x-9, guy.z) < 5) return ['Listen to the ship frame', () => { a.p5 = 1; saveJ(); tone([330, 392, 494, 587]); say('The frame hums. Two more legs answer, far away, under a curved metal roof where flying machines sleep.'); talk('A hangar. Of course they put it in a hangar.', 2); goal('Follow the signal to the old hangar'); }]; return a0.call(r); };
  r.start = () => { s0.call(r); if (J.act?.p5 === 2) { J.act.p5 = 3; J.act.legs = Math.max(J.act.legs || 0, 6); saveJ(); HG.chase = null;
    setTimeout(() => { say('Legs five and six click onto the frame. Six of eight.'); talk('Six. Two more and she flies.', 2); tone([523, 659, 784, 1047]); }, 900);
    setTimeout(() => { if (!R_) return; radioHiss(); say('The Smile, in the static: “Six. Two more, little thief.”'); setTimeout(() => { radioHiss(); goal('Next: legs 7 and 8 (coming soon)'); talk('He keeps watching. Let him.', 2); }, 2600); }, 4200); } };
  return r; }; }
/* ---------- where the hangar is: a flat, open spot off a road ---------- */
const HG = { f: null, find: 0, g: [], cams: [], sus: 0, alarm: 0, t: 0, chase: null, arr: 0, ey: 0 };
function hangPlace() { const a = J.act.hang; if (a) { const p = llw(a.la, a.lo); if (Math.hypot(p[0]-me().x, p[1]-me().z) > 3500 || !world.ready(p[0], p[1])) return null; const f = { x: p[0], z: p[1], yaw: a.yaw, w: world }; f.y = world.land(f.x, f.z); return f; }
  const m = me(); for (let n = 0; n < 60; n++) { const r = 900+Math.random()*1200, h = Math.random()*6.283, x = m.x+Math.cos(h)*r, z = m.z+Math.sin(h)*r; if (!world.ready(x, z) || world.lakeAt(x, z) || world.wallAt(x, z, 34)) continue; const R = world.nearestRoad(x, z, 320); if (!R) continue; const q = R.L.pts[R.i], d = Math.hypot(q[0]-x, q[1]-z); if (d < 40 || d > 220) continue; const yaw = Math.atan2(q[1]-z, q[0]-x);
    let lo = 1e9, hi = -1e9; for (let i = -32; i <= 20; i += 13) for (let k = -20; k <= 20; k += 10) { const p = facAt({ x, z, yaw }, [i, k]), y = world.land(...p); if (world.lakeAt(...p) || world.wallAt(p[0], p[1], 2)) { lo = -1e9; break; } lo = Math.min(lo, y); hi = Math.max(hi, y); } if (hi-lo > (n < 45 ? 4 : 6)) continue;
    const ll = world.ll(x, z); J.act.hang = { la: +ll[1].toFixed(5), lo: +ll[0].toFixed(5), yaw: +yaw.toFixed(3) }; saveJ(); const f = { x, z, yaw, w: world }; f.y = world.land(x, z); return f; } return null; }
/* ---------- the hangar from outside, in its own frame: +x points at the road ---------- */
const HR = 12, HX0 = -24, HX1 = 8, ARCN = 22, HLAMP = [[16, -18], [16, 18], [-30, -18], [-30, 18]], HCAMP = [[-31, -19], [-31, 19]];
const hangOut = (() => { const g = new Geo(), l = new Geo(), sk = hex('#8a8e94'), sk2 = hex('#7b7f86'), rb = hex('#585c63'), dk = hex('#1c1e23'), cn = hex('#6d6a64'), mt = hex('#3b4048'), ap = hex('#2c2c2f');
  const P = (x, i) => { const a = i/ARCN*Math.PI; return [x, Math.sin(a)*HR, Math.cos(a)*HR]; };
  for (let i = 0; i < ARCN; i++) g.quad(P(HX0, i), P(HX1, i), P(HX1, i+1), P(HX0, i+1), i%2 ? sk : sk2);
  for (let x = HX0; x <= HX1; x += 4) for (let i = 0; i < ARCN; i++) { const a = P(x, i), b = P(x, i+1), o = 1.03; g.quad([x-.12, a[1]*o, a[2]*o], [x+.12, a[1]*o, a[2]*o], [x+.12, b[1]*o, b[2]*o], [x-.12, b[1]*o, b[2]*o], rb); }
  for (const [x, s] of [[HX1, 1], [HX0, -1]]) for (let i = 0; i < ARCN; i++) { const a = P(x, i), b = P(x, i+1); g.tri([x, 0, 0], s > 0 ? b : a, s > 0 ? a : b, cn); }
  /* the big front doors, with a yellow and black stripe, and the small back door */ g.box(HX1, HX1+.35, 0, 9.2, -7.4, 7.4, dk, false); g.box(HX1+.35, HX1+.4, 0, 9.2, -.06, .06, hex('#111214'), false); for (let i = 0; i < 15; i++) g.box(HX1+.36, HX1+.42, 9.2, 9.8, -7.4+i, -6.4+i, hex(i%2 ? '#1a1a1a' : '#f2b91e'), false);
  g.box(HX0-.3, HX0, 0, 2.3, -.7, .7, hex('#3e4a3a'), false); g.box(HX0-.34, HX0-.3, 1.0, 1.15, .35, .55, hex('#c8c8c8'), false); l.box(HX0-.5, HX0-.3, 2.5, 2.65, -.25, .25, [1, .55, .2], false);
  g.box(HX1+1.5, HX1+14, .01, .06, -9, 9, ap, false); for (let x = HX1+2; x < HX1+14; x += 2.2) g.box(x, x+1.1, .06, .07, -.1, .1, hex('#e6d58a'), false);
  /* a big red star-less sign over the door, the old number */ g.box(HX1+.05, HX1+.2, 10.4, 11.2, -3, 3, hex('#8c2a22'), false); g.box(HX1+.2, HX1+.24, 10.55, 11.05, -2.6, 2.6, hex('#e9e2d0'), false);
  /* fence, gate gap on the road side */ for (let x = -32; x <= 20; x += 3) for (const z of [-20, 20]) g.cyl([x, 1.3, z], .05, .05, 2.6, 'y', mt, 6, false); for (let z = -20; z <= 20; z += 3) { g.cyl([-32, 1.3, z], .05, .05, 2.6, 'y', mt, 6, false); if (Math.abs(z) > 4) g.cyl([20, 1.3, z], .05, .05, 2.6, 'y', mt, 6, false); }
  for (const y of [.9, 2.5]) { g.box(-32, 20, y, y+.05, -20.03, -19.97, mt, false); g.box(-32, 20, y, y+.05, 19.97, 20.03, mt, false); g.box(-32.03, -31.97, y, y+.05, -20, 20, mt, false); g.box(19.97, 20.03, y, y+.05, -20, -4.5, mt, false); g.box(19.97, 20.03, y, y+.05, 4.5, 20, mt, false); }
  for (let x = -31; x < 20; x += .9) for (const z of [-20, 20]) g.box(x, x+.06, 2.62, 2.75, z-.06, z+.06, hex('#9aa0a6'), false);
  /* floodlights */ for (const [x, z] of HLAMP) { g.cyl([x, 3.9, z], .13, .1, 7.8, 'y', mt, 8, false); g.box(x-.5, x+.5, 7.7, 8.1, z-.3, z+.3, dk, false); l.box(x-.45, x+.45, 7.6, 7.72, z-.25, z+.25, [1, 1, 1], false); }
  /* the two cameras on poles at the back corners */ for (const [x, z] of HCAMP) { g.cyl([x, 2.6, z], .1, .08, 5.2, 'y', mt, 8, false); }
  /* guard shack */ g.box(13, 16, 0, 2.7, -16, -13, hex('#c9c2b0'), false); g.box(12.8, 16.2, 2.7, 2.95, -16.2, -12.8, hex('#6b2b2b'), false); l.box(16.02, 16.06, 1.2, 2.1, -15.4, -13.6, [1, .85, .55], false);
  /* old fuel drums and crates by the side */ for (let i = 0; i < 4; i++) g.cyl([-6+i*1.3, .45, -14.5], .42, .42, .9, 'y', hex(i%2 ? '#4d5a3c' : '#6b3b28'), 10, false); for (let i = 0; i < 3; i++) g.box(-14+i*2.4, -12+i*2.4, 0, 1.8, 13.5, 15.5, hex('#56603f'), false);
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
/* the guards walk these loops, in the hangar's own frame */
const HROUTE = [[[18, -18], [18, 18], [10, 18], [10, -18]], [[-29, -17], [-29, 17], [-27, 17], [-27, -17]]];
function hangGuards(f) { HG.g = HROUTE.map((r, i) => { const p = facAt(f, r[0]); return { k: [8, 10][i], i: [8, 10][i], x: p[0], z: p[1], y: world.land(...p), yaw: f.yaw, ph: i, r, n: 1, go: 0, sp: 0, aim: 0, wait: 0, w: 0, seen: 0 }; }); HG.cams = HCAMP.map((c, i) => ({ c, a: 0, ph: i*2.1 })); }
const camAim = (f, q, t) => { const base = i => (i ? -Math.PI/2 : Math.PI/2)+f.yaw, s = Math.sin(t*.35+q.ph); return base(HG.cams.indexOf(q))+(HG.cams.indexOf(q) ? 1 : -1)*(.55+.5*s); };
/* each tick: find the hangar, the guards walk and look, the cameras sweep */
HOOK.tick.push(dt => { const a = J.act; if (!a || !S.ready || R_ || Y) return;
  if (a.p4 === 3 && !a.p5) { if (!CUT) goal('Go to your bunker and listen to the ship frame'); return; }
  if (a.p5 !== 1 && !(a.p5 === 2 && HG.chase)) { if (a.p5 === 2 && !CUT) goal('Bring the legs home to the bunker'); return; }
  if (a.p5 === 2) return chaseTick(dt);
  HG.t += dt; if (!HG.f || HG.f.w !== world) { HG.find -= dt; if (HG.find > 0) return; HG.find = 1; HG.f = hangPlace(); if (!HG.f) return; hangGuards(HG.f); }
  if (CUT) return; const f = HG.f, m = me(), d = Math.hypot(m.x-f.x, m.z-f.z);
  if (!HG.alarm) { if (d > 170) goal(`Follow the signal to the old hangar · ${Math.round(d*3.28/50)*50} ft`); else if (!a.hgW) goal(`Watch the guards: ${HG.g.filter(q => q.seen >= 4).length} of 2`, HG.g.filter(q => q.seen >= 4).length/2); else if (!a.hgD) goal('Find a way in, around the back. Stay out of the cameras'); else goal('Sneak in the small back door'); }
  if (d > 420) return; if (d < 230 && !HG.arr) { HG.arr = 1; talk('There. A curved roof. The legs are in there, I can feel them.', 3); say('A Cold War hangar. Two guards, two cameras on the back corners. Stay out of their lights.'); }
  for (const q of HG.g) { if (q.wait > 0) { q.wait -= dt; q.sp = 0; q.go = 0; q.yaw += Math.sin(HG.t*.9+q.ph)*dt*.6; } else { const tg = facAt(f, q.r[q.n]), dx = tg[0]-q.x, dz = tg[1]-q.z, l = Math.hypot(dx, dz); if (l < .6) { q.n = (q.n+1)%q.r.length; q.wait = 2.5+q.ph*1.5; } else { const s = HG.alarm ? 3.4 : 1.35; q.yaw += wrapA(Math.atan2(dz, dx)-q.yaw)*Math.min(1, dt*3); q.x += Math.cos(q.yaw)*s*dt; q.z += Math.sin(q.yaw)*s*dt; q.sp = s; q.go = 1; } } q.y = world.land(q.x, q.z);
    const vx = m.x-q.x, vz = m.z-q.z, vd = Math.hypot(vx, vz), ang = Math.abs(wrapA(Math.atan2(vz, vx)-q.yaw)), reach = (S.foot ? (guy.v > 3 ? 19 : 14) : 34)*(SKY.day > .5 ? 1.6 : 1);
    if (!HG.alarm && vd < reach && ang < .55) HG.sus += dt*(1.6-vd/reach)*(S.foot && guy.v < .4 ? .55 : 1.4); else if (!HG.alarm && vd < 70 && vd > 6) q.seen = Math.min(9, q.seen+dt*(ang > .9 ? 1 : .4));
    if (HG.alarm) { q.yaw = Math.atan2(vz, vx); q.aim = 1; } else q.aim = 0; }
  for (const q of HG.cams) { q.a = camAim(f, q, HG.t); const p = facAt(f, q.c), vx = m.x-p[0], vz = m.z-p[1], vd = Math.hypot(vx, vz), ang = Math.abs(wrapA(Math.atan2(vz, vx)-q.a)); if (!HG.alarm && vd < 18 && vd > 1.5 && ang < .3) HG.sus += dt*1.3; }
  const n = HG.g.filter(q => q.seen >= 4).length; for (const q of HG.g) if (q.seen >= 4 && !q.noted) { q.noted = 1; tone([523, 659]); say(`Noted: guard ${n} walks ${['the front, by the big doors', 'the back fence'][HG.g.indexOf(q)]}.`); }
  if (!a.hgW && n >= 2) { a.hgW = 1; saveJ(); talk('Two guards. Same loops. The cameras swing slow.', 2.5); }
  if (a.hgW && !a.hgD && S.foot) { const p = facIn(f, guy.x, guy.z); if (Math.hypot(p[0]-HX0+1.5, p[1]) < 4.5) { a.hgD = 1; saveJ(); tone([392, 523, 784]); talk('A small door in the back. Rusty lock. That is my way in.', 3); } }
  if (!HG.alarm) { HG.sus = Math.max(0, HG.sus-dt*.25); if (HG.sus > .05) eye(HG.sus > .6 ? 'They are looking at you' : 'Careful', HG.sus, HG.sus > .6 ? '#ff4a3a' : '#ffb02e'); else if (HG.ey) eye(null); HG.ey = HG.sus > .05;
    if (HG.sus >= 1) { HG.alarm = 1; say('Guard: “Movement at the back! Lights, LIGHTS!”'); radioHiss(); zap(700, 690, 1.2, .14, 'square'); talk('They saw me. Back off. Back off.', 2); goal('Get away from the hangar'); navigator.vibrate?.([80, 40, 80]); } }
  else { eye('Spotted. Get far away', clampN(1-(d-60)/160, 0, 1), '#ff4a3a'); if (d > 230) { HG.alarm = 0; HG.sus = 0; eye(null); HG.ey = 0; say('They lost you. Try again, slower. Crouch, and stay out of the lights and the cameras.'); hangGuards(f); } } });
/* walking up to the small back door */
HOOK.action.push(() => { const a = J.act, f = HG.f; if (!f || f.w !== world || a?.p5 !== 1 || R_ || CUT || !S.foot) return null; const p = facIn(f, guy.x, guy.z); if (Math.hypot(p[0]-HX0+1.2, p[1]) > 2.6) return null;
  if (HG.alarm) return ['Locked out', () => say('Not with everybody looking. Get away, then come back quiet.')];
  return ['Sneak in the back door', () => { HG.alarm = 0; HG.sus = 0; eye(null); noiseHit(900, 2, .12, .3); white(1); setTimeout(() => { enterRealm(hangIn()); white(0); }, 300); }]; });
/* draw it */
HOOK.draw.push((t, seen) => { const f = HG.f, a = J.act; if (!f || f.w !== world || !(a?.p5 >= 1) || Math.hypot(f.x-cx(), f.z-cz()) > 1400 || !seen(f.x, f.y+6, f.z, 40)) return; const T = M.mul(M.move(f.x-cx(), f.y-.15, f.z-cz()), M.rotY(-f.yaw));
  gfx.set({ uM: T, uGloss: .35, uEmit: 0, uTintK: 0 }); gfx.draw(hangOut.g); gfx.set({ uEmit: 3, uGloss: 0 }); gfx.draw(hangOut.l); gfx.set({ uEmit: 0 });
  if (a.p5 === 1) { for (const q of HG.g) if (seen(q.x, q.y+1, q.z, 2)) CRW.draw(q); for (const q of HG.cams) { const p = facAt(f, q.c), y = f.y+5.2, e = [p[0]+Math.cos(q.a)*.6, y-.1, p[1]+Math.sin(q.a)*.6]; seg([p[0], y, p[1]], e, .22, [.85, .87, .9]); } gfx.set({ uTintK: 0, uEmit: 0 }); } });
HOOK.glass.push((t, c) => { const f = HG.f, a = J.act; if (!f || f.w !== world || CUT || !(a?.p5 >= 1)) return; const m = me(), d = Math.hypot(m.x-f.x, m.z-f.z); SPC.inWorld(c, t, Q => {
  if (a.p5 === 1 && d > 160) { const P = [f.x-cx(), f.y, f.z-cz()]; for (let i = 0; i < 14; i++) Q.glow(V.add(P, [0, i*14, 0]), 9+i*.6, [.75, .45, 1], .05*(1-i/14)*(.7+.3*Math.sin(t*2))); } if (d > 700) return;
  for (const L of HLAMP) { const p = facAt(f, L), y = f.y+7.6; Q.glow([p[0]-cx(), y, p[1]-cz()], 1.3, [1, .96, .86], 1, 9); Q.glow([p[0]-cx(), y, p[1]-cz()], 8, [1, .93, .8], .2); }
  if (a.p5 !== 1) return; for (const q of HG.g) { const g = TEAM.gun(q), e = [q.x+Math.cos(q.yaw)*13-cx(), q.y+.05, q.z+Math.sin(q.yaw)*13-cz()]; Q.beam(g, e, .3, [1, .95, .8], .1); Q.glow(e, 2.6, [1, .95, .8], .28); Q.glow(g, .16, [1, 1, .95], 1, 9); }
  for (const q of HG.cams) { const p = facAt(f, q.c), s = [p[0]+Math.cos(q.a)*.7-cx(), f.y+5.1, p[1]+Math.sin(q.a)*.7-cz()], e = [p[0]+Math.cos(q.a)*12-cx(), world.land(p[0]+Math.cos(q.a)*12, p[1]+Math.sin(q.a)*12)+.05, p[1]+Math.sin(q.a)*12-cz()]; Q.beam(s, e, .25, [1, .3, .25], .08); Q.glow(e, 2.8, [1, .35, .3], .2); Q.glow(s, .1, [1, .1, .1], (Math.sin(t*6) > 0 ? 1 : .3), 9); } }); });
XL.push(() => { const f = HG.f; if (!f || f.w !== world || !(J.act?.p5 >= 1) || Math.hypot(cx()-f.x, cz()-f.z) > 420) return []; const L = HLAMP.map(q => { const p = facAt(f, [q[0]+(q[0] > 0 ? -4 : 4), q[1]*.7]); return [p[0], p[1], f.y+6.5, 28, [1.5, 1.4, 1.2], 2.4]; }); if (J.act.p5 === 1) for (const q of HG.g) L.push([q.x+Math.cos(q.yaw)*7, q.z+Math.sin(q.yaw)*7, q.y+1.2, 9, [1.3, 1.25, 1.1], 2]); return L; });
/* you cannot walk or drive through the hangar or the shack */
{ const w0 = walk; walk = dt => { const x = guy.x, z = guy.z; w0(dt); const f = HG.f; if (!f || f.w !== world || HOOK.realm) return; const p = facIn(f, guy.x, guy.z); if (p[0] > HX0-.4 && p[0] < HX1+.5 && Math.abs(p[1]) < HR+.3 || p[0] > 12.8 && p[0] < 16.2 && p[1] > -16.2 && p[1] < -12.8) { guy.x = x; guy.z = z; } };
  const d0 = drive; drive = dt => { const x = car.x, z = car.z; d0(dt); const f = HG.f; if (!f || f.w !== world || CUT || HOOK.realm) return; const p = facIn(f, car.x, car.z); if (p[0] > HX0-3 && p[0] < HX1+3 && Math.abs(p[1]) < HR+3 || p[0] > 10.5 && p[0] < 18.5 && p[1] > -18.5 && p[1] < -10.5) { car.x = x; car.z = z; car.v *= -.2; } }; }
/* no trees on the hangar */
{ const c0 = HOOK.clr; HOOK.clr = () => { const q = c0?.(); if (q) return q; const f = HG.f; return f && f.w === world && !HOOK.realm && J.act?.p5 >= 1 && Math.hypot(f.x-cx(), f.z-cz()) < 450 ? [...facAt(f, [-6, 0]), 36] : null; }; }

/* ---------- inside the hangar ---------- */
const HLEG = [{ x: 2, z: -6.5, a: 0 }, { x: 3, z: 6.5, a: Math.PI }], HCP = [[-21.5, 0], [-2, 0]];
const HCRATE = [[-12, -7, 2.4, 1.6], [-12, 7.5, 1.6, 2.4], [-6, 8, 2.2, 2.2], [15, -6, 2.4, 2.4], [16, 7, 1.8, 1.8], [-16, -8, 1.6, 1.6]];
const hangInM = (() => { const g = new Geo(), l = new Geo(), sk = hex('#5b5f66'), sk2 = hex('#52565c'), rb = hex('#3a3d42'), fl = hex('#4a4a48'), fl2 = hex('#3f3f3d'), wd = hex('#7a6040'), cn = hex('#5f5c57');
  const P = (x, i, r = HR) => { const a = i/ARCN*Math.PI; return [x, Math.sin(a)*r, Math.cos(a)*r]; }, X0 = -20, X1 = 20;
  for (let i = 0; i < ARCN; i++) g.quad(P(X0, i), P(X0, i+1), P(X1, i+1), P(X1, i), i%2 ? sk : sk2);
  for (let x = X0+2; x < X1; x += 4) for (let i = 0; i < ARCN; i++) { const a = P(x, i, HR-.15), b = P(x, i+1, HR-.15); g.quad([x-.15, a[1], a[2]], [x-.15, b[1], b[2]], [x+.15, b[1], b[2]], [x+.15, a[1], a[2]], rb); }
  for (const [x, s] of [[X1, -1], [X0, 1]]) for (let i = 0; i < ARCN; i++) { const a = P(x, i), b = P(x, i+1); g.tri([x, 0, 0], s > 0 ? b : a, s > 0 ? a : b, cn); }
  for (let x = X0; x < X1; x += 4) for (let z = -12; z < 12; z += 4) g.box(x, x+4, -.1, 0, z, z+4, (x/4+z/4)%2 ? fl : fl2, false);
  for (let x = X0+1; x < X1-1; x += 2.5) g.box(x, x+1.2, .001, .012, -.08, .08, hex('#c9b23a'), false);
  /* the big doors from inside, and the small back door */ g.box(X1-.35, X1, 0, 9.2, -7.4, 7.4, hex('#24272c'), false); g.box(X0, X0+.2, 0, 2.3, -.7, .7, hex('#3e4a3a'), false);
  /* crates */ for (const [x, z, w, d] of HCRATE) { g.box(x-w/2, x+w/2, 0, Math.min(w, d)*1.1, z-d/2, z+d/2, wd, false); g.box(x-w/2-.02, x+w/2+.02, Math.min(w, d)*.5-.06, Math.min(w, d)*.5+.06, z-d/2-.02, z+d/2+.02, hex('#3b2a1a'), false); }
  /* the two long open crates the legs lie in */ for (const L of HLEG) { const c = Math.cos(L.a), s = Math.sin(L.a), W = (u, v) => [L.x+c*u-s*v, L.z+s*u+c*v]; for (const v of [-1.3, 1.3]) { const p0 = W(-4.5, v), p1 = W(4.5, v); g.box(Math.min(p0[0], p1[0])-.1, Math.max(p0[0], p1[0])+.1, 0, 1.1, Math.min(p0[1], p1[1])-.1, Math.max(p0[1], p1[1])+.1, wd, false); } for (const u of [-4.5, 4.5]) { const p = W(u, 0); g.box(p[0]-.1, p[0]+.1, 0, 1.1, p[1]-1.3, p[1]+1.3, wd, false); } }
  /* hanging lamps */ for (const x of [-14, -4, 6, 15]) { g.cyl([x, 9.2, 0], .03, .03, 5.6, 'y', rb, 6, false); g.cyl([x, 6.3, 0], .9, .25, .6, 'y', hex('#2d3a2d'), 12, false); l.cyl([x, 5.98, 0], .8, .8, .04, 'y', [1, 1, 1], 12, false); }
  /* an old jet under a tarp, by the big doors */ g.cyl([13, 1.6, 0], 1.3, 1.0, 9, 'x', hex('#45505a'), 14, false); g.box(11, 14.5, 1.5, 1.7, -4.5, 4.5, hex('#3e4851'), false); g.box(8.2, 9.4, 1.6, 3.8, -.1, .1, hex('#3e4851'), false);
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
const HIN = { cp: 0, legs: 0, pull: -1, film: 0, dr: [] };
const droneSpawn = () => [[[-14, -3], [-14, 4], [-4, 4], [-4, -3]], [[0, 0], [8, 0], [8, -9], [0, -9]], [[6, 9], [14, 9], [14, 2], [6, 2]]].map((r, i) => ({ r, n: 1, x: r[0][0], z: r[0][1], y: 4.2, yaw: 0, hp: 3, st: 'patrol', t: i, fire: 0, dead: 0, i, sus: 0, ph: i*1.7 }));
const droneBeam = q => { const a = q.yaw+Math.sin(q.t*1.3+q.ph)*.25; return [q.x+Math.cos(a)*2.6, q.z+Math.sin(a)*2.6]; };
function hangIn() { Object.assign(HIN, { cp: 0, legs: J.act.legsH || 0, pull: -1, film: 0, dr: droneSpawn() }); CRH.hp = 100;
  const inArch = (x, z, r) => x > -19.6+r && x < 19.4-r && Math.abs(z) < HR-.8-r;
  const hitBox = (x, z, r) => HCRATE.some(([cx2, cz2, w, d]) => Math.abs(x-cx2) < w/2+r && Math.abs(z-cz2) < d/2+r) || HLEG.some(L => { const c = Math.cos(L.a), s = Math.sin(L.a), dx = x-L.x, dz = z-L.z, u = dx*c+dz*s, v = -dx*s+dz*c; return Math.abs(u) < 4.6+r && Math.abs(v) < 1.4+r; }) || Math.abs(x-13) < 4.6+r && Math.abs(z) < 1.5+r || Math.abs(x-12.75) < 1.75+r && Math.abs(z) < 4.5+r;
  return { at: [-18.6, 0], yaw: 0, out: 'Leave the hangar', gun: true, near: .08, get top() { return Math.max(3, Math.sqrt(Math.max(0, HR*HR-guy.z*guy.z))-1.5); }, back: 4.4,
    solid: (x, z, r) => !inArch(x, z, r) || hitBox(x, z, r),
    light: t => { const al = HIN.dr.some(q => !q.dead && q.st === 'alert'); return al ? { bg: [.02, .005, .005], sun: [.35, .1, .08], amb: [.2+.1*Math.sin(t*8), .06, .05], gnd: [.08, .02, .02], lamp: .9, fog: [1/60, 4] } : { bg: [.008, .01, .014], sun: [.2, .22, .26], amb: [.11, .12, .14], gnd: [.06, .06, .065], lamp: 1, fog: [1/55, 4] }; },
    targets: () => HIN.dr.filter(q => !q.dead).map(q => ({ x: q.x, y: q.y, z: q.z, r: .7, hit: (ch) => { q.hp -= ch ? 3 : 1; q.st = 'alert'; if (au) zap(900, 200, .2, .08, 'square'); if (q.hp <= 0) { q.dead = .01; if (au) { zap(500, 50, .6, .12, 'sawtooth'); noiseHit(300, 1, .3, .8, 'lowpass'); } for (let k = 0; k < 10; k++) puff(q.x, q.y, q.z, [1, .6, .3], .8, .1, .8, (Math.random()-.5)*4, Math.random()*2, (Math.random()-.5)*4, 1); say(HIN.dr.every(d => d.dead) ? 'All three drones down.' : 'Drone down.'); } } })),
    respawn() { const p = HCP[HIN.cp]; Object.assign(guy, { x: p[0], z: p[1], y: 0, v: 0 }); for (const q of HIN.dr) if (!q.dead) { q.st = 'patrol'; q.sus = 0; q.x = q.r[0][0]; q.z = q.r[0][1]; q.n = 1; } },
    start() { say('Inside. Dark, cold, and something small and red is buzzing up near the roof.'); talk('Drones. Stay out of the red light, or knock them down.', 2); goal(HIN.legs >= 2 ? 'Leave the hangar' : 'Find the legs. Two long crates.'); },
    stop() { if (HIN.legs >= 2 && J.act.p5 === 1) { J.act.p5 = 2; saveJ(); setTimeout(() => craneMeet(), 700); } },
    tick(dt, t) { roomFilm(dt); gnTick(dt); crTick(dt, true); if (!CUT) droneTick(dt); for (let i = HIN.cp+1; i < HCP.length; i++) if (Math.hypot(guy.x-HCP[i][0], guy.z-HCP[i][1]) < 3) { HIN.cp = i; say('Checkpoint.'); } },
    action() { if (CUT || CRH.down > 0) return null; for (const [i, L] of HLEG.entries()) if (HIN.legs === i && Math.hypot(guy.x-L.x, guy.z-L.z) < 5) return ['Cut the straps', () => hangLegFilm(i)]; return null; },
    draw(t) { const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .3, uEmit: 0, uTintK: 0 }); gfx.draw(hangInM.g); gfx.set({ uM: O, uEmit: 2.2, uTint: [1, .95, .85], uTintK: 1, uGloss: 0 }); gfx.draw(hangInM.l); gfx.set({ uEmit: 0, uTintK: 0 });
      for (const [i, L] of HLEG.entries()) { if (HIN.legs > i && HIN.pull !== i) continue; const up = HIN.pull === i ? ease(clampN(HIN.film/3, 0, 1)) : 0, c = Math.cos(L.a), s = Math.sin(L.a), a = [L.x-c*3.6, .55+up*.6, L.z-s*3.6], b = [L.x+c*.6, .7+up*2.2, L.z+s*.6], e = [L.x+c*3.8, .6+up*1.2, L.z+s*3.8];
        seg(a, b, .45, [.09, .1, .12]); seg(b, e, .35, [.09, .1, .12]); seg(V.add(a, [0, .1, 0]), b, .47, [.35, .9, 1], .8); if (HIN.pull !== i) for (const u of [-2, 1.5]) seg([L.x+c*u-s*1.3, 1.15, L.z+s*u+c*1.3], [L.x+c*u+s*1.3, 1.15, L.z+s*u-c*1.3], .06, [.75, .55, .15]); }
      for (const q of HIN.dr) { if (q.dead > 1.2) continue; const dy = q.dead ? -Math.min(q.y-.25, q.dead*q.dead*6) : Math.sin(q.t*3)*.08, y = q.y+dy, c = Math.cos(q.yaw), s = Math.sin(q.yaw);
        seg([q.x-c*.35, y, q.z-s*.35], [q.x+c*.35, y, q.z+s*.35], .22, [.16, .17, .19]); for (const k of [0, 1, 2, 3]) { const a = k*1.5708+.785, ax = q.x+Math.cos(a+q.yaw)*.55, az = q.z+Math.sin(a+q.yaw)*.55; seg([q.x, y+.05, q.z], [ax, y+.08, az], .05, [.2, .21, .23]); const sp = q.dead ? 0 : t*40+k; seg([ax-Math.cos(sp)*.25, y+.14, az-Math.sin(sp)*.25], [ax+Math.cos(sp)*.25, y+.14, az+Math.sin(sp)*.25], .02, [.6, .62, .65]); } }
      gfx.set({ uTintK: 0, uEmit: 0 }); gDraw(); },
    glass(t, c) { gGlass(c); for (const x of [-14, -4, 6, 15]) glowAt(c, x, 5.9, 0, 2.2, [1, .93, .8], .12);
      for (const [i, L] of HLEG.entries()) if (HIN.legs <= i) glowAt(c, L.x, 1.2, L.z, 2.8, [.35, .9, 1], .2+.07*Math.sin(t*2+i));
      for (const q of HIN.dr) { if (q.dead) continue; const red = q.st === 'alert' ? [1, .15, .1] : [1, .35, .25], g = droneBeam(q); glowAt(c, q.x+Math.cos(q.yaw)*.4, q.y-.05, q.z+Math.sin(q.yaw)*.4, .12, red, 1); for (let k = 1; k <= 8; k++) { const u = k/8; glowAt(c, q.x+(g[0]-q.x)*u, q.y*(1-u)+.05, q.z+(g[1]-q.z)*u, .25+u*.9, red, .07); } glowAt(c, g[0], .06, g[1], 1.6, red, q.st === 'alert' ? .35 : .22); if (q.flash > 0) glowAt(c, q.x, q.y-.2, q.z, .5, [1, .9, .5], q.flash*3); } } }; }
function droneTick(dt) { for (const q of HIN.dr) { q.t += dt; if (q.flash > 0) q.flash -= dt; if (q.dead) { q.dead += dt; continue; } const dx = guy.x-q.x, dz = guy.z-q.z, d = Math.hypot(dx, dz);
    if (q.st === 'patrol') { const tg = q.r[q.n], tx = tg[0]-q.x, tz = tg[1]-q.z, l = Math.hypot(tx, tz); if (l < .4) q.n = (q.n+1)%q.r.length; else { q.yaw += wrapA(Math.atan2(tz, tx)-q.yaw)*Math.min(1, dt*2.5); q.x += Math.cos(q.yaw)*1.6*dt; q.z += Math.sin(q.yaw)*1.6*dt; }
      const g = droneBeam(q), lit = Math.hypot(guy.x-g[0], guy.z-g[1]) < 1.9 && CRH.down <= 0; q.sus = lit ? q.sus+dt*(guy.v > 3 ? 2.2 : 1.4) : Math.max(0, q.sus-dt*.6); if (q.sus > 0) eye(q.sus > .6 ? 'The drone sees you' : 'Careful', q.sus, q.sus > .6 ? '#ff4a3a' : '#ffb02e'); else if (!HIN.dr.some(w => w.sus > 0)) eye(null);
      if (q.sus >= 1) { q.st = 'alert'; q.sus = 0; eye(null); if (au) { zap(1200, 600, .5, .1, 'square'); } say('A drone beeps and turns red.'); } }
    else { q.yaw += wrapA(Math.atan2(dz, dx)-q.yaw)*Math.min(1, dt*4); if (d > 4) { q.x += Math.cos(q.yaw)*2.8*dt; q.z += Math.sin(q.yaw)*2.8*dt; } q.fire -= dt; if (q.fire <= 0 && d < 16 && CRH.down <= 0) { q.fire = 1.1; q.flash = .12; if (au) zap(1800, 300, .12, .08, 'square'); if (Math.random() < (guy.v > 3 ? .45 : .75)) crHurt(10); } if (d > 26) { q.st = 'patrol'; } } } }
function hangLegFilm(i) { const L = HLEG[i]; HIN.pull = i; HIN.film = 0;
  film({ len: 6.5, cap: [[0, ''], [.4, i ? 'Crushy: Last one. Up you come.' : 'Crushy: Easy… easy…'], [3.4, i ? 'Crushy: Six of eight.' : 'Crushy: Five.']],
    on(t, dt) { HIN.film = t; Object.assign(guy, { x: L.x-Math.cos(L.a)*0-Math.sin(L.a)*2.2, z: L.z-Math.sin(L.a)*0+Math.cos(L.a)*2.2, yaw: L.a-Math.PI/2, v: 0 }); POSE.k = t < 1.2 ? 'flash' : null; if (t > .6 && !this.b) { this.b = 1; if (au) { zap(80, 1600, .5, .2, 'sawtooth'); noiseHit(2000, 1, .3, .5); } for (let k = 0; k < 12; k++) puff(L.x, 1.1, L.z, [.75, .6, .4], .8, .15, 1, (Math.random()-.5)*4, 1+Math.random()*2, (Math.random()-.5)*4, 1); } },
    rcam(t) { const c = Math.cos(L.a), s = Math.sin(L.a); return [shk([L.x-c*6-s*5-cx(), 3.4, L.z-s*6+c*5-cz()], t > .6 && t < 1.4 ? .04 : .004), [L.x-cx(), 1.2, L.z-cz()], .95]; },
    end() { POSE.k = null; HIN.pull = -1; HIN.legs = i+1; J.act.legsH = HIN.legs; saveJ(); tone([392, 523, 659, 784]); if (i === 0) { HIN.cp = 1; say('One leg free. The drones heard that.'); goal('Get the other leg'); for (const q of HIN.dr) if (!q.dead) q.st = 'alert'; } else { say('Both legs. Folded, heavy, humming. Now get out the back.'); goal('Leave the hangar'); } } }); }

/* ---------- Agent Crane, face to face. He does not shoot. ---------- */
function craneMeet() { const f = HG.f; if (!f || f.w !== world || R_ || CUT) { if (J.act.p5 === 2) chaseStart(); return; } const p0 = facAt(f, [HX0-9, 3]), g0 = facAt(f, [HX0-1.6, 0]);
  Object.assign(guy, { x: g0[0], z: g0[1], yaw: Math.atan2(p0[1]-g0[1], p0[0]-g0[0]), v: 0 }); HG.alarm = 0; HG.sus = 0; eye(null);
  const cr = person(2, p0[0], p0[1], Math.atan2(g0[1]-p0[1], g0[0]-p0[0]), { stay: 1 });
  film({ len: 17, X: p0[0], Z: p0[1], clear: 14, cap: [[0, 'Agent Crane: Hold it right there.'], [3, 'Agent Crane: Twenty years I waited for one of you to come back.'], [7.2, 'Crushy: I do not want to hurt anybody. I just want to go home.'], [11, 'Agent Crane: …Then go. Before the others get here.'], [14.2, 'Agent Crane: This is not over.']],
    start() { if (au) noiseHit(400, 1, .3, .8); },
    on(t) { if (cr) { cr.v = 0; cr.want = 0; cr.y = world.land(cr.x, cr.z); } guy.v = 0; if (t > 14 && !this.h) { this.h = 1; if (au) noiseHit(60, .5, 2.5, 3, 'lowpass'); say('Rotor noise. Somewhere over the hill.'); } },
    cam(t) { const q = (p, h) => [p[0]-cx(), world.land(...p)+h, p[1]-cz()], k = ease(t/17); if (t < 7) return [q(facAt(f, [HX0-4+k*2, -6]), 1.7), q(facAt(f, [HX0-5.5, 1.4]), 1.5), .85]; if (t < 11) return [q(facAt(f, [HX0-9.5, 5]), 1.8), q(g0, 1.5), .8]; return [q(facAt(f, [HX0-3, -4.5]), 1.6), q(p0, 1.6), .8]; },
    end() { if (cr) { const i = folk.indexOf(cr); if (i >= 0) folk.splice(i, 1); } J.act.craneMet = 1; saveJ(); chaseStart(); } }); }
/* ---------- the getaway: a helicopter with a searchlight; lose it and the Spark opens a ring home ---------- */
function chaseStart() { const m = me(); HG.chase = { t: 0, d: 0, x: m.x+40, z: m.z+40, y: (world.land(m.x, m.z) || 0)+45, r: 0, last: { x: m.x, z: m.z }, said: 0 }; radioHiss(); say('A helicopter swings over the hill. Its searchlight finds you.'); talk('Truck. Now. Go go go.', 2); goal(S.foot ? 'Get in your truck!' : 'Drive! Lose the helicopter'); navigator.vibrate?.([100, 60, 100]); }
const CHL = ['Radio: “Eagle One, I have the vehicle. Box truck, heading out.”', 'Radio: “Do NOT lose that truck.”', 'Radio: “He is faster than he looks…”', 'Radio: “Losing visual. Losing visual!”'];
function chaseTick(dt) { const C = HG.chase; if (!C || CUT) return; const m = me(); C.t += dt; const step = Math.hypot(m.x-C.last.x, m.z-C.last.z); if (!S.foot && step < 40) C.d += step; C.last = { x: m.x, z: m.z };
  const k = Math.min(1, C.d/900), lag = 6+k*60, tx = m.x-Math.cos(C.t*.3)*lag*.5, tz = m.z-Math.sin(C.t*.3)*lag*.5; C.x += (tx-C.x)*Math.min(1, dt*(.9-.6*k)); C.z += (tz-C.z)*Math.min(1, dt*(.9-.6*k)); C.y = (world.land(C.x, C.z) || 0)+38+k*20; C.r += dt*30;
  if (S.foot) goal('Get in your truck!'); else goal('Drive! Lose the helicopter', k);
  const n = Math.floor(k*CHL.length); if (n > C.said && n <= CHL.length) { C.said = n; radioHiss(); say1(CHL[n-1]); }
  if (C.d >= 900 && !S.foot && !CUT) { C.done = 1; HG.chase = null; ringHome(); } }
HOOK.draw.push((t, seen) => { const C = HG.chase; if (!C || R_ || !seen(C.x, C.y, C.z, 8)) return; const a = C.t*.3+Math.PI, c = Math.cos(a), s = Math.sin(a), B = [C.x, C.y, C.z], dk = [.08, .09, .1];
  seg(V.add(B, [-c*2.2, 0, -s*2.2]), V.add(B, [c*1.6, .1, s*1.6]), 1.1, dk); seg(V.add(B, [-c*2, .3, -s*2]), V.add(B, [-c*7, .8, -s*7]), .25, dk); seg(V.add(B, [-c*7, .4, -s*7]), V.add(B, [-c*7, 1.6, -s*7]), .12, dk);
  for (const o of [-.8, .8]) seg(V.add(B, [-c*1.6-s*o, -1.1, -s*1.6+c*o]), V.add(B, [c*1.6-s*o, -1.1, s*1.6+c*o]), .07, dk);
  for (const k2 of [0, 1]) { const r = C.r+k2*1.5708; seg(V.add(B, [-Math.cos(r)*5.5, .9, -Math.sin(r)*5.5]), V.add(B, [Math.cos(r)*5.5, .9, Math.sin(r)*5.5]), .08, [.15, .15, .16]); }
  gfx.set({ uTintK: 0, uEmit: 0 }); });
HOOK.glass.push((t, c) => { const C = HG.chase; if (!C || R_) return; const m = me(), gy = world.land(m.x, m.z); SPC.inWorld(c, t, Q => { const s = [C.x-cx(), C.y-1.2, C.z-cz()], e = [m.x-cx(), gy+.1, m.z-cz()]; Q.beam(s, e, 1.8, [.95, .97, 1], .12); Q.glow(e, 5, [.95, .97, 1], .35); Q.glow(s, .35, [1, 1, 1], 1, 9); Q.glow(V.add(s, [0, 1.6, 0]), .12, Math.sin(t*7) > 0 ? [1, .1, .1] : [.1, .2, 1], 1, 9); }); });
XL.push(() => { const C = HG.chase; if (!C || R_) return []; const m = me(); return [[m.x, m.z, world.land(m.x, m.z)+8, 18, [1.6, 1.6, 1.7], 2.2]]; });
function ringHome() { if (RUN || HOOK.realm || CUT) return; const s0 = { x: car.x, z: car.z, y: car.y }, a = car.yaw, gx = car.x+Math.cos(a)*16, gz = car.z+Math.sin(a)*16, gy = world.land(gx, gz);
  film({ len: 4.8, X: gx, Z: gz, clear: 22, cap: [[0, 'The searchlight drifts away. They lost you.'], [1.6, 'Crushy: Spark. Take us home.'], [2.8, 'A ring of light opens on the road.']],
    on(t) { const k = ease((t-1.8)/2.8); car.x = s0.x+Math.cos(a)*17*k; car.z = s0.z+Math.sin(a)*17*k; car.y = world.ground(car.x, car.z, car.y); white(ease((t-4)/.7)); if (t < .1) tone([131, 165, 196]); },
    cam(t) { const e = [s0.x-Math.cos(a-.5)*13-cx(), 0, s0.z-Math.sin(a-.5)*13-cz()]; e[1] = Math.max(s0.y+3.4, world.land(e[0]+cx(), e[2]+cz())+1.6); return [e, [gx-cx(), gy+3, gz-cz()], 1]; },
    draw(t) { const o = ease((t-1.4)/1.6); if (o <= 0) return; gfx.set({ uM: M.mul(M.mul(M.move(gx-cx(), gy+3.4*o-2*(1-o), gz-cz()), M.rotY(a)), scaleM(.2+.8*o)), uGloss: .5, uEmit: .1 }); gfx.draw(ringKit.g); gfx.set({ uEmit: 1.8, uTint: [.5, .9, 1], uTintK: 1 }); gfx.draw(ringKit.l); gfx.set({ uEmit: 0, uTint: [1, 1, 1], uTintK: 0, uGloss: 0 }); },
    glass(t, c) { const o = ease((t-1.4)/1.6); if (o <= 0) return; for (let i = 0; i < 4; i++) glowAt(c, gx+Math.cos(a)*i, gy+3.4, gz+Math.sin(a)*i, 5.2*o, i ? [.5, .85, 1] : [.02, .03, .06], i ? .22 : .9); },
    end() { Object.assign(car, s0, { v: 0 }); enterRealm(baseRoom()); white(1); let o = 1; const w = setInterval(() => { white(Math.max(0, o -= .05)); if (o <= 0) clearInterval(w); }, 30); } }); }
