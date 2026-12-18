/* SKY: the game always uses the real time and the real weather at the spot where the truck is (which is where you are on a real trip).
   The sun is worked out from the clock and the map spot, so it works with no signal. Weather: open-meteo.com, checked every 10 minutes and after every 12 miles. */
const SKY = { el: 0, az: 180, at: 0, try: 0, ll: null, temp: null, wind: 0, busy: false, live: null }; let clockOf = () => Date.now();
function sunAt(ms, lon, lat) { // low-precision almanac formula, good to a fraction of a degree
  const r = Math.PI/180, n = ms/864e5+2440587.5-2451545, L = (280.46+.9856474*n)*r, g = (357.528+.9856003*n)*r, l = L+(1.915*Math.sin(g)+.02*Math.sin(2*g))*r, e = (23.439-4e-7*n)*r;
  const ra = Math.atan2(Math.cos(e)*Math.sin(l), Math.cos(l)), dec = Math.asin(Math.sin(e)*Math.sin(l)), h = ((18.697374558+24.06570982441908*n)*15+lon)*r-ra, p = lat*r;
  return [Math.asin(Math.sin(p)*Math.sin(dec)+Math.cos(p)*Math.cos(dec)*Math.cos(h))/r, (Math.atan2(-Math.sin(h), Math.tan(dec)*Math.cos(p)-Math.sin(p)*Math.cos(h))/r+360)%360]; }
function mixT(a, b, k) { const o = {}; for (const n in a) o[n] = Array.isArray(a[n]) ? V.mix(a[n], b[n], k) : a[n]+(b[n]-a[n])*k; return o; }
function realLight() { const e = SKY.el, A = TIMES; let T = e >= 16 ? A.day : e >= 4 ? mixT(A.sunset, A.day, (e-4)/12) : e >= -3 ? A.sunset : e >= -12 ? mixT(A.sunset, A.night, (-3-e)/9) : A.night; S.time = e > 8 ? 'day' : e > -6 ? 'sunset' : 'night';
  if (e > -6) { const el = Math.max(9, e)*Math.PI/180, az = SKY.az*Math.PI/180, q = [Math.sin(az)*Math.cos(el), Math.sin(el), -Math.cos(az)*Math.cos(el)], k = Math.min(1, (e+6)/3); T = { ...T, sun: V.norm(V.mix(V.norm(A.night.sun), q, k)) }; if (k < 1) T.sunC = V.mix(A.night.sunC, T.sunC, k); } else T = { ...T, sun: V.norm(A.night.sun) };
  return T; }
blend = dt => { const k = calm ? 1 : 1-Math.exp(-dt*4), T = wxLight(realLight()); for (const n in T) light[n] = Array.isArray(T[n]) ? V.mix(light[n], T[n], k) : light[n]+(T[n]-light[n])*k; };
const kindOf = w => w >= 95 ? 'storm' : w >= 85 || w >= 71 && w < 78 ? 'snow' : w >= 51 ? 'rain' : w >= 45 ? 'fog' : w >= 3 ? 'cloud' : 'clear';
const clockNow = () => new Date(clockOf()).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }), wxNow = () => SKY.at ? `${WXN[WX.kind]}, ${SKY.temp}°F` : 'not loaded yet';
async function realWeather(tell) { if (SKY.busy) return; SKY.busy = true; SKY.try = Date.now(); const q = world.ll(car.x, car.z), ok = new AbortController(), t = setTimeout(() => ok.abort(), 12000);
  try { const r = await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${q[1].toFixed(2)}&longitude=${q[0].toFixed(2)}&current=temperature_2m,weather_code,wind_speed_10m&temperature_unit=fahrenheit&wind_speed_unit=mph`, { signal: ok.signal }); if (!r.ok) throw 0; const c = (await r.json()).current; if (!Number.isFinite(c?.weather_code) || !Number.isFinite(c.temperature_2m)) throw 0;
    const k = kindOf(c.weather_code), first = !SKY.at, turned = k !== WX.kind; WX.kind = k; Object.assign(SKY, { at: Date.now(), ll: q, temp: Math.round(c.temperature_2m), wind: Math.round(c.wind_speed_10m || 0), live: true }); if (first || turned || tell) say(`Real weather here: ${WXN[k].toLowerCase()}, ${SKY.temp}°F, wind ${SKY.wind} mph.${SKY.temp <= 34 ? ' Real roads could be icy.' : ''}`);
  } catch { SKY.live = false; if (tell) say(SKY.at ? 'No answer from the weather service. Keeping the last real weather.' : 'No answer from the weather service. I will keep trying.'); } finally { clearTimeout(t); SKY.busy = false; labels(); } }
function skyTick() { if (!S.ready) return; const q = world.ll(me().x, me().z); [SKY.el, SKY.az] = sunAt(clockOf(), q[0], q[1]); const now = Date.now(), far = SKY.ll && Math.hypot((q[0]-SKY.ll[0])*53, (q[1]-SKY.ll[1])*69) > 12; if (!document.hidden && now-SKY.try > (SKY.live ? far ? 3e4 : 6e5 : 6e4)) realWeather(); $('alt').textContent = `${feet(me().y)} ft · ${clockNow()}${SKY.at ? ` · ${SKY.temp}°F` : ''}`; }
setInterval(skyTick, 1000); addEventListener('visibilitychange', () => { if (!document.hidden && S.ready) { SKY.try = Math.min(SKY.try, Date.now()-54e4); skyTick(); } });
{ const L0 = labels, E0 = enter, M0 = moreTick; labels = () => { L0(); $('time').textContent = `Time: ${clockNow()}`; $('wx').textContent = 'Weather: '+wxNow(); };
  moreTick = (dt, t) => { const a = $('alt').textContent; M0(dt, t); if (a) $('alt').textContent = a; };
  enter = async (...a) => { const r = await E0(...a); SKY.try = 0; skyTick(); for (let i = 0; i < 90; i++) blend(.1); return r; }; }
$('time').onclick = () => say(`It is ${clockNow()}. The sun and moon here follow the real clock.`); $('wx').onclick = () => { $('menu').hidden = true; realWeather(true); }; $('wxr').hidden = true;
