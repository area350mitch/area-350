/* THE FINALE "Siege at the Bunker" (picked Dec 23): the ship is whole but needs one big charge from the Spark.
   Agent Crane calls: everyone is coming tonight, and he is on your side now. The Smile and his crawlers swarm the hill
   over your bunker. Hold the hill with Crane's soldiers while the ship charges, beat The Smile for good, and the ship
   bursts out of the hillside. The ending (go home or stay) comes after its own picks. The truck never takes damage. */
const FN = { ch: 0, wave: 0, sp: 0, sold: [], tr: [], boss: 0, sn: [], said: 0 };
/* ---------- the bunker: charge the ship, then go up top ---------- */
{ const b0 = baseRoom; baseRoom = () => { const r = b0(), a0 = r.action, s0 = r.start, g0 = r.glass;
  r.action = () => { const a = J.act || {}; if (CUT) return a0.call(r);
    if (a.p6 >= 7 && !a.fin && Math.hypot(guy.x-9, guy.z) < 5) return ['Charge the ship', chargeFilm];
    if (a.fin === 1 && (Math.hypot(guy.x-9, guy.z) < 6 || guy.x < -15)) return ['Go up top!', () => { white(1); setTimeout(() => { leaveRealm(true); enterRealm(hillTop()); white(0); }, 400); }];
    if (a.fin >= 3 && Math.hypot(guy.x-9, guy.z) < 5) return ['Look at the ship', () => say('Charged, glowing, humming. She is ready to go wherever you choose.')];
    return a0.call(r); };
  r.start = () => { s0.call(r); const a = J.act || {}; if (a.fin === 2) { a.fin = 3; saveJ(); setTimeout(() => { say('The ship sets down gently in the bunker again, glowing and fully charged.'); talk('We did it. She is ready. Now… where do we go?', 3); tone([523, 659, 784, 1047, 1319, 1568]); goal('Next: the ending, your choice (coming soon)'); }, 900); }
    else if (a.fin === 1) setTimeout(() => { if (R_ && !CUT) { say('Thumps on the roof. They are still up there.'); goal('Go up top and hold the hill'); } }, 900);
    else if (a.p6 >= 7 && !a.fin && a.p6 !== 6) setTimeout(() => { if (R_ && !CUT && !J.act.fin) goal('Walk to the ship and charge it'); }, 9000); };
  r.glass = (t, c) => { g0?.call(r, t, c); const a = J.act || {}; if (a.fin >= 1) { const k = a.fin >= 3 ? 1 : .5+.5*Math.sin(t*6); glowAt(c, 9, 2.2, 0, 4.4, [.35, .95, 1], .2*k); for (let i = 0; i < 12; i++) { const u = (t*.8+i/12)%1; glowAt(c, 9+Math.cos(i)*u*3, .3+u*3, Math.sin(i)*u*3, .3, [.5, .95, 1], .5*(1-u)); } } };
  return r; }; }
function chargeFilm() { const sn = {};
  film({ len: 19, cap: [[0, 'Crushy: Okay, Spark. Everything you have got. Fill her up.'], [3.4, 'The Spark pours into the ship. It will take a while, and it is LOUD.'], [6.6, 'Radio: This is Agent Crane. They are all coming tonight. Him, and the ones I used to work for.'], [10.6, 'Radio: I am on your side now. My team is on the way.'], [14, 'The Smile, in the static: Knock knock, little thief.'], [16.4, 'Crushy: He is on the hill. Right above us.']],
    start() { if (au) zap(60, 240, 3, .2, 'sawtooth'); },
    on(t) { Object.assign(guy, { x: 6.2, z: -1.6, yaw: .3, v: 0 }); POSE.k = t < 3 ? 'flash' : null; if (t > 6.6 && !sn.r) { sn.r = 1; radioHiss(); } if (t > 14 && !sn.s) { sn.s = 1; radioHiss(); if (au) noiseHit(60, .5, 1.4, 3, 'lowpass'); navigator.vibrate?.([150, 80, 150]); } $('qface')?.classList.toggle('on', t > 14 && t < 16.2); $('qface')?.classList.toggle('glitch', t > 14 && t < 16.2); if (t > 16.6 && !sn.b) { sn.b = 1; if (au) { noiseHit(90, .6, .5, 1.5, 'lowpass'); setTimeout(() => au && noiseHit(90, .6, .5, 1.5, 'lowpass'), 500); } } },
    rcam(t) { const k = ease(t/19); return [shk([9-7+k*2-cx(), 2.4+k, 5.5-k*2-cz()], t > 16.6 && t < 18 ? .03 : .004), [9-cx(), 2, -cz()], .9]; },
    end() { $('qface')?.classList.remove('on', 'glitch'); POSE.k = null; J.act.fin = 1; saveJ(); tone([330, 311, 294]); goal('Go up top and hold the hill'); talk('Nobody touches my ship.', 2); } }); }
/* the world map says where you stand in the finale */
HOOK.tick.push(() => { const a = J.act; if (!a || !S.ready || R_ || Y || CUT) return; if (a.p6 >= 7 && !a.fin) goal('Go to your bunker and charge the ship'); else if (a.fin === 1) goal('Go to your bunker. They are on the hill'); else if (a.fin >= 2) goal('Next: the ending, your choice (coming soon)'); });
/* ---------- the hill over the bunker ---------- */
const HILLR = 26, HATCH = [0, 0], TRUCKP = [7, -7];
const hillM = (() => { const g = new Geo(), l = new Geo(), gr = hex('#3d4a35'), gr2 = hex('#35422f'), cn = hex('#8c8a84'), dk = hex('#1e2024'), rk = hex('#5b5852'), pn = hex('#1f3324'), tr = hex('#4a3a2a'), sb = hex('#a08a62');
  lathe(g, [[HILLR+14, -6], [HILLR+4, -1.2], [HILLR, -.2], [HILLR-6, 0], [.01, 0]], 40, (i, k) => (i+k)%2 ? gr : gr2);
  /* the bunker hatch: a concrete ring and two big steel doors with yellow and black stripes */ g.box(-5, 5, 0, .35, -4, 4, cn, false); for (const s of [-1, 1]) { g.box(-4.2, 4.2, .35, .5, s > 0 ? .06 : -3.4, s > 0 ? 3.4 : -.06, dk, false); for (let i = 0; i < 8; i++) g.box(-4.2+i*1.05, -3.7+i*1.05, .5, .52, s*3.1-.2, s*3.1+.2, hex(i%2 ? '#1a1a1a' : '#f2b91e'), false); }
  l.box(-4.2, 4.2, .5, .53, -.06, .06, [.4, .95, 1], false);
  /* sandbag half-walls where the soldiers stand */ for (const [x, z, a] of [[-6, 8, 0], [8, 6, 1.1], [-8, -7, 2.4]]) for (let i = -2; i <= 2; i++) { const c = Math.cos(a), s = Math.sin(a), px = x+c*i*.9, pz = z+s*i*.9; g.box(px-.45, px+.45, 0, .45, pz-.3, pz+.3, sb, false); g.box(px-.4, px+.4, .45, .85, pz-.28, pz+.28, sb, false); }
  /* rocks and pines around the rim */ for (let i = 0; i < 22; i++) { const a = i/22*6.283+Math.sin(i*3)*.1, r = HILLR-1.5+((i*7)%4); g.box(Math.cos(a)*r-1, Math.cos(a)*r+1, -.2, .8+((i*5)%3)*.4, Math.sin(a)*r-.8, Math.sin(a)*r+.8, rk, false); }
  for (let i = 0; i < 16; i++) { const a = i/16*6.283+.2, r = HILLR+3+((i*3)%5), x = Math.cos(a)*r, z = Math.sin(a)*r, h = 6+((i*7)%5); g.cyl([x, .8, z], .25, .25, 1.6, 'y', tr, 6, false); g.cyl([x, 1.6+h*.35, z], 2, .2, h*.7, 'y', pn, 7, false); }
  /* a vent pipe and a floodlight pole */ g.cyl([-3, 1, 6], .35, .35, 2, 'y', hex('#6b6f75'), 10, false); g.cyl([4, 3.5, 5], .12, .1, 7, 'y', hex('#4a4f57'), 6, false); g.box(3.6, 4.4, 6.8, 7.2, 4.7, 5.3, dk, false); l.box(3.65, 4.35, 6.72, 6.8, 4.75, 5.25, [1, 1, 1], false);
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
/* the ship, for the lift-off: a dark saucer with a glowing ring and eight legs */
const shipM = (() => { const g = new Geo(), l = new Geo(), hl = hex('#2a2e36');
  lathe(g, [[.01, -.9], [3, -.7], [5.6, -.1], [6.2, .2], [5.4, .6], [2.6, 1.2], [.01, 1.3]], 36, hl);
  lathe(l, [[2.4, 1.2], [1.6, 2.2], [.01, 2.4]], 24, [.45, .85, 1]);
  for (let i = 0; i < 24; i++) { const a = i/24*6.283; l.box(Math.cos(a)*5.9-.2, Math.cos(a)*5.9+.2, .15, .35, Math.sin(a)*5.9-.2, Math.sin(a)*5.9+.2, [.55, .95, 1], false); }
  return { g: gfx.mesh(g), l: gfx.mesh(l) }; })();
function hillTop() { Object.assign(FN, { ch: J.act.finCh || 0, wave: 0, sp: 3, tr: [], boss: 0, said: 0, sn: [] }); CRW2 = []; CRH.hp = 100;
  FN.sold = [[-6, 9, -1.4], [9, 6.6, -.4], [-9, -7.6, 2.4]].map(([x, z, yaw], i) => ({ k: i === 1 ? 10 : 8, i: 8, x, z, y: 0, yaw, ph: i, go: 0, sp: 0, aim: 1, fire: 1+i, tg: null }));
  Object.assign(SM, { x: 0, z: -14, hp: 60, st: 'wait', t: 0, bl: [], blink: 0, call: 0, down: 0, gone: 0, c1: 0, c2: 0 });
  const day = (SKY.day ?? 0) > .5;
  return { at: [-1, 5.5], yaw: Math.PI/2, out: 'Back into the bunker', gun: true, near: .08, top: 12, back: 4.6,
    solid: (x, z, r) => Math.hypot(x, z) > HILLR-1.6-r || Math.abs(x) < 4.2+r && Math.abs(z) < 3.4+r && FN.boss < 3 || Math.hypot(x-TRUCKP[0], z-TRUCKP[1]) < 2.6+r,
    light: t => { const al = .5+.5*Math.sin(t*5); return day ? { bg: [.5, .62, .78], sun: [1, .95, .85], amb: [.45, .5, .55], gnd: [.25, .27, .22], lamp: .2, fog: [1/220, 10] } : { bg: [.012, .018, .035], sun: [.2, .24, .36], amb: [.12+.05*al*(FN.boss < 2 ? 1 : 0), .13, .2], gnd: [.06, .07, .06], lamp: 1, fog: [1/110, 6] }; },
    targets: () => [...CRW2.filter(c => !c.dead).map(c => ({ x: c.x, y: c.y+.35, z: c.z, r: .55, hit: crawlHit(c) })), ...(SM.st === 'fight' && SM.blink <= 0 ? [{ x: SM.x, y: 2.2, z: SM.z, r: 1.2, hit: ch => finHit(ch ? 3 : 1) }] : [])],
    respawn() { Object.assign(guy, { x: -1, z: 5.5, y: 0, v: 0 }); for (const c of CRW2) if (!c.dead && Math.hypot(c.x-guy.x, c.z-guy.z) < 8) { c.x *= 1.8; c.z *= 1.8; const r = Math.hypot(c.x, c.z); if (r > HILLR-3) { c.x *= (HILLR-3)/r; c.z *= (HILLR-3)/r; } } SM.bl = []; },
    start() { if (FN.boss >= 2) return; say(day ? 'Up top, in broad daylight. Black shapes are pouring out of the trees.' : 'Up top. The night is full of green eyes, all around the hill.'); talk('Hold the hill until she is charged.', 2); radioHiss(); setTimeout(() => R_ && say1('Radio: Crane here. My people are on the sandbags. We have got your back.'), 2600); goal('Hold the hill: ship charging', FN.ch); },
    stop() { if (J.act.fin === 1) J.act.finCh = Math.min(FN.ch, .95); CRW2 = []; SM.bl = []; saveJ(); setTimeout(() => { if (!R_) { white(1); enterRealm(baseRoom()); setTimeout(() => white(0), 120); } }, 60); },
    tick(dt, t) { roomFilm(dt); gnTick(dt); crTick(dt, true); if (CUT) return; crawlTick(dt); siegeTick(dt, t); if (FN.boss === 1 || FN.boss === 2) smTick(dt); },
    action() { return null; },
    draw(t) { const O = M.move(-cx(), 0, -cz()); gfx.set({ uM: O, uGloss: .25, uEmit: 0, uTintK: 0 }); gfx.draw(hillM.g); gfx.set({ uM: O, uEmit: 2.4, uTint: [1, 1, 1], uTintK: 0, uGloss: 0 }); gfx.draw(hillM.l); gfx.set({ uEmit: 0 });
      crawlDraw(t); for (const q of FN.sold) CRW.draw(q); gfx.set({ uTintK: 0, uEmit: 0 });
      /* your truck, parked by the hatch: a simple white box truck with the cab toward the hatch */ { const [x, z] = TRUCKP, a = .9, c = Math.cos(a), s = Math.sin(a); seg([x-c*2.6, 1.8, z-s*2.6], [x+c*.8, 1.8, z+s*.8], 1.25, [.9, .88, .84]); seg([x+c*1.4, 1.2, z+s*1.4], [x+c*2.7, 1.2, z+s*2.7], .9, [.85, .84, .8]); for (const u of [-1.8, 2]) for (const v of [-1, 1]) seg([x+c*u-s*v, .45, z+s*u+c*v], [x+c*u-s*v*1.15, .45, z+s*u+c*v*1.15], .45, [.1, .1, .1]); }
      if (SM.st === 'fight' || SM.st === 'down') if (SM.blink <= 0) smDraw(t); gfx.set({ uTintK: 0, uEmit: 0 }); gDraw(); },
    glass(t, c) { crawlGlass(c); gGlass(c); glowAt(c, 4, 6.7, 5, 1, [1, 1, .95], .9); if (!day) glowAt(c, 2, .3, 2.5, 9, [1, .95, .85], .08);
      const k = .5+.5*Math.sin(t*5); glowAt(c, 0, .6, 0, 5+FN.ch*3, [.35, .95, 1], .1+.25*FN.ch*k);
      for (const s of FN.tr) glowAt(c, s.a[0]+(s.b[0]-s.a[0])*s.u, 1.2, s.a[1]+(s.b[1]-s.a[1])*s.u, .22, [1, .9, .55], 1);
      for (const q of FN.sold) if (q.flash > 0) glowAt(c, q.x+Math.cos(q.yaw)*.8, 1.35, q.z+Math.sin(q.yaw)*.8, .35, [1, .85, .4], 1);
      if (SM.st === 'fight' && SM.blink <= 0) smGlass(c, t); for (const b of SM.bl) { glowAt(c, b.x, b.y, b.z, .35, [.4, 1, .55], 1); glowAt(c, b.x, b.y, b.z, 1.1, [.3, 1, .5], .3); }
      for (const p of FN.sn) glowAt(c, p[0], p[1], p[2], WX.kind === 'snow' ? .06 : .03, WX.kind === 'snow' ? [1, 1, 1] : [.7, .8, 1], .7); } }; }
/* the siege: waves of crawlers from the trees, Crane's soldiers shooting from the sandbags, the charge filling up */
function siegeTick(dt, t) {
  /* the real weather, up on the hill */ if (WX.kind === 'snow' || WX.kind === 'rain') { const n = WX.kind === 'snow' ? 40 : 60; while (FN.sn.length < n) FN.sn.push([guy.x+(Math.random()-.5)*24, 6+Math.random()*6, guy.z+(Math.random()-.5)*24]); for (const p of FN.sn) { p[1] -= dt*(WX.kind === 'snow' ? 1.2 : 9); if (WX.kind === 'snow') p[0] += Math.sin(t+p[2])*dt*.5; if (p[1] < 0) { p[0] = guy.x+(Math.random()-.5)*24; p[1] = 9+Math.random()*3; p[2] = guy.z+(Math.random()-.5)*24; } } }
  const live = CRW2.filter(c => !c.dead);
  if (FN.boss === 0) { if (CRH.down <= 0) FN.ch = Math.min(1, FN.ch+dt/120); goal('Hold the hill: ship charging', FN.ch);
    FN.sp -= dt; if (FN.sp <= 0 && live.length < 11) { FN.wave++; FN.sp = 8; const n = 3+Math.min(3, FN.wave>>1), a0 = Math.random()*6.283; for (let i = 0; i < n; i++) { const a = a0+(i-n/2)*.25, r = HILLR-2.5; CRW2.push({ x: Math.cos(a)*r, z: Math.sin(a)*r, y: 0, st: 'twist', tw: Math.random()*.4, hp: 2, t: 0, yaw: a+Math.PI, atk: 0, dead: 0, i: CRW2.length, home: [Math.cos(a)*r, Math.sin(a)*r] }); } if (au) noiseHit(1800, 2, .15, .4); if (FN.wave === 1) say('Here they come!'); }
    const L = [[.25, 'Radio: Charge at a quarter. Keep them off the hatch!'], [.5, 'Crushy: Halfway! Hang on, girl.'], [.75, 'Radio: Three quarters. Something big is coming up the hill.']]; if (FN.said < L.length && FN.ch >= L[FN.said][0]) { const l = L[FN.said++][1]; if (l.startsWith('Radio')) { radioHiss(); say1(l); } else talk(l.slice(8), 2); tone([523, 659]); }
    if (FN.ch >= 1) bossIn(); }
  /* soldiers pick a crawler and shoot */ for (const q of FN.sold) { q.fire -= dt; if (q.flash > 0) q.flash -= dt; const tg = live.filter(c => c.st !== 'ceil').sort((a, b) => Math.hypot(a.x-q.x, a.z-q.z)-Math.hypot(b.x-q.x, b.z-q.z))[0] || (SM.st === 'fight' ? SM : null);
    if (tg) { q.yaw += wrapA(Math.atan2(tg.z-q.z, tg.x-q.x)-q.yaw)*Math.min(1, dt*5); if (q.fire <= 0 && Math.hypot(tg.x-q.x, tg.z-q.z) < 22) { q.fire = 2.2+Math.random()*1.6; q.flash = .1; FN.tr.push({ a: [q.x+Math.cos(q.yaw)*.8, q.z+Math.sin(q.yaw)*.8], b: [tg.x, tg.z], u: 0 }); if (au) zap(1500, 400, .08, .05, 'square'); if (tg === SM) { if (Math.random() < .5) finHit(1, 1); } else if (Math.random() < .6) crawlHit(tg)(false, [0, 0, 0]); } } }
  if (FN.boss === 2) { FN.dn += dt; if (FN.dn > 3.2) liftOff(); }
  for (const s of FN.tr) s.u += dt*9; FN.tr = FN.tr.filter(s => s.u < 1);
  CRW2 = CRW2.filter(c => !c.dead || c.dead < 3); }
/* The Smile comes up the hill */
function bossIn() { FN.boss = 1; J.act.finCh = 1; saveJ(); SM.st = 'intro';
  film({ len: 10, cap: [[0, 'The charge needle hits full. Then every crawler on the hill stops and turns.'], [3.2, 'He walks up out of the trees, taller than the floodlight.'], [6, 'The Smile: You built it for me. How kind.'], [8.2, 'Crushy: It is not yours. It never was.']],
    start() { if (au) { noiseHit(60, .5, 1.2, 3, 'lowpass'); zap(50, 40, 3, .25, 'sawtooth'); } for (const c of CRW2) if (!c.dead) c.st = 'twist', c.tw = -9; },
    on(t) { guy.v = 0; SM.z = -22+Math.min(1, t/6)*9; SM.x = 0; $('qface')?.classList.toggle('on', t > 6 && t < 8); $('qface')?.classList.toggle('glitch', t > 6 && t < 8); },
    rcam(t) { const k = ease(t/10); return [[6-cx(), 2+k*1.5, 2-cz()], [SM.x-cx(), 2.6+k, SM.z-cz()], .9]; },
    end() { $('qface')?.classList.remove('on', 'glitch'); SM.st = 'fight'; SM.t = 0; for (const c of CRW2) if (!c.dead) c.st = 'run'; goal('Beat The Smile, for good', 1); talk('Everybody, light him up!', 2); radioHiss(); say1('Radio: All units, fire on the tall one!'); } }); }
function finHit(n, quiet) { if (SM.st !== 'fight') return; SM.hp -= n; goal('Beat The Smile, for good', clampN(SM.hp/60, 0, 1)); if (!quiet && au) zap(300, 90, .25, .12, 'sawtooth'); if (SM.hp <= 0) return finDown();
  if (SM.hp <= 40 && !SM.c1 || SM.hp <= 20 && !SM.c2) { if (SM.hp <= 20) SM.c2 = 1; else SM.c1 = 1; say('He screams. More crawlers come out of the trees.'); for (let k = 0; k < 4; k++) { const a = Math.random()*6.283, r = HILLR-3; CRW2.push({ x: Math.cos(a)*r, z: Math.sin(a)*r, y: 0, st: 'run', hp: 2, t: 0, yaw: a+Math.PI, atk: 0, dead: 0, i: CRW2.length, home: [0, 0] }); } } }
function finDown() { SM.st = 'down'; SM.t = 0; SM.bl = []; FN.boss = 2; if (au) { zap(900, 40, 1.8, .25, 'sawtooth'); noiseHit(150, .6, .8, 2.4, 'lowpass'); } for (let k = 0; k < 40; k++) puff(SM.x, 2, SM.z, [.3, 1, .55], .9, .25, 2, (Math.random()-.5)*7, Math.random()*5, (Math.random()-.5)*7, 1);
  for (const c of CRW2) if (!c.dead) c.dead = .01; say('His grin flickers… and goes out. Every crawler on the hill goes still.'); FN.dn = 0; }
/* the ship bursts out of the hill */
function liftOff() { if (!R_ || R_.out !== 'Back into the bunker') return; J.act.fin = 2; saveJ(); FN.boss = 3; const sn = {};
  film({ len: 16, cap: [[0, 'The hatch doors shake. Dirt and stones jump off the hill.'], [3, 'The doors blow open and the ship rises out of the bunker, every leg lit up.'], [7, 'Radio: …Crane to everyone. Hold fire. Let them go.'], [10, 'Crushy climbs aboard. Colorado spreads out below, real lights, real sky.'], [13.4, 'Crushy: Not yet, girl. First we decide where we are going.']],
    start() { if (au) { noiseHit(50, .5, 2.4, 3, 'lowpass'); zap(40, 300, 6, .22, 'sawtooth'); } navigator.vibrate?.([300, 100, 300, 100, 600]); },
    on(t, dt) { Object.assign(guy, { x: 8, z: 8, yaw: -2.3, v: 0 }); if (t < 3 && Math.random() < dt*40) puff((Math.random()-.5)*8, .5, (Math.random()-.5)*6, [.5, .45, .35], .6, .2, 1.4, (Math.random()-.5)*3, 2+Math.random()*3, (Math.random()-.5)*3); if (t > 3 && !sn.o) { sn.o = 1; if (au) noiseHit(80, .5, 1, 2, 'lowpass'); for (let k = 0; k < 40; k++) puff((Math.random()-.5)*6, 1, (Math.random()-.5)*6, [.6, .55, .45], .8, .3, 2, (Math.random()-.5)*8, 3+Math.random()*6, (Math.random()-.5)*8); } white(ease((t-14.8)/1.2)); },
    rcam(t) { const k = ease(t/16); return [shk([16-k*4-cx(), 3+k*14, 16-k*2-cz()], t < 3.6 ? .04 : .006), [0-cx(), 2+liftY(t)*.9, -cz()], .95]; },
    draw(t) { const y = liftY(t); if (t < 2.9) return; gfx.set({ uM: M.mul(M.move(-cx(), y, -cz()), M.rotY(t*.4)), uGloss: .6, uEmit: .1, uTintK: 0 }); gfx.draw(shipM.g); gfx.set({ uEmit: 2.2, uTintK: 0 }); gfx.draw(shipM.l); gfx.set({ uEmit: 0, uGloss: 0 });
      for (let i = 0; i < 8; i++) { const a = i/8*6.283+.39+t*.4, x = Math.cos(a), z = Math.sin(a); seg([x*4.6, y-.4, z*4.6], [x*6.2, y-3, z*6.2], .22, [.15, .16, .19]); seg([x*4.7, y-.4, z*4.7], [x*6.25, y-2.9, z*6.25], .07, [.35, .9, 1], 1.4); } gfx.set({ uTintK: 0, uEmit: 0 }); },
    glass(t, c) { if (t < 2.9) return; const y = liftY(t); glowAt(c, 0, y-1.2, 0, 9, [.35, .9, 1], .25); for (let k = 1; k < 8; k++) glowAt(c, 0, y-1-k*1.4, 0, 2.4+k*.5, [.4, .9, 1], .06); },
    end() { white(1); setTimeout(() => leaveRealm(true), 300); } }); }
const liftY = t => t < 3 ? -3 : -3+Math.pow(Math.min(t-3, 11), 1.6)*1.1;
