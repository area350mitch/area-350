from t1 import *
r=open('/home/claude/co/room.js').read()
r=r.replace("robot: 'Chrome robot' }, guySet","robot: 'Chrome robot', astro: 'x', cowboy: 'x', hiker: 'x', trucker: 'x' }, guySet",1)
r=r.replace("neon: ['#a24dff', '#101018', '#0a0a10', '#00e5ff', '#101018'] }[k]","neon: ['#a24dff', '#101018', '#0a0a10', '#00e5ff', '#101018'], astro: ['#63d06a', '#eceef0', '#dfe3e6', '#ff7a2a', '#8a9097'], cowboy: ['#6fc46a', '#b5342c', '#34507e', '#e8c25a', '#5a3620'], hiker: ['#8fd0c8', '#f2932e', '#37413a', '#2a6a5a', '#4a3322'], trucker: ['#8fc46a', '#7a2a2a', '#2c3440', '#e9e4d6', '#241c16'] }[k]",1)
props="""if (k === 'astro') { tube(g, [[0, .44, .14, .17], [0, .5, .15, .18], [0, .53, .13, .16]], 18, () => trim, true); g.box(-.27, -.12, .08, .48, -.15, .15, hex('#c3c9cf')); g.box(.125, .165, .2, .34, -.08, .08, hex('#aeb6be')); for (const [z, c] of [[-.05, '#ff3b3b'], [0, '#3aa0ff'], [.05, '#ffd23f']]) g.box(.165, .175, .28, .31, z-.014, z+.014, hex(c)); }
if (k === 'cowboy') { for (const s of [-1, 1]) g.box(.05, .15, .06, .46, s*.15-.05, s*.15+.05, boot); g.cyl([.14, .08, 0], .045, .045, .02, 'x', trim, 14); tube(g, [[.02, .5, .1, .12], [.03, .46, .12, .15], [.09, .4, .03, .05]], 14, () => hex('#f2e6c8'), true); }
if (k === 'hiker') { for (const y of [.14, .24, .34, .44]) g.cyl([0, y, 0], .142, .142, .012, 'y', shirt.map(v => v*.7), 20); g.box(-.3, -.13, .06, .56, -.15, .15, trim); g.cyl([-.22, .62, 0], .065, .065, .34, 'z', hex('#b53a2c'), 14); for (const s of [-1, 1]) g.box(.1, .15, .12, .48, s*.1-.02, s*.1+.02, trim); }
if (k === 'trucker') { for (const y of [.12, .24, .36]) g.cyl([0, y, 0], .146, .155, .016, 'y', hex('#c9a24a'), 20); for (const s of [-1, 1]) g.box(.02, .155, .08, .47, s*.14-.045, s*.14+.045, hex('#4a5a70')); }
if (k === 'gray')"""
r=r.replace("if (k === 'gray')",props,1)
hats="""if (k === 'astro') { tube(g, [[-.1, .0, .09, .11], [-.13, .1, .18, .2], [-.14, .24, .205, .235], [-.14, .36, .18, .2], [-.14, .45, .09, .1], [-.14, .465, .01, .01]], 22, (t, a) => hex('#e6e9ec'), true); for (let i = 0; i < 9; i++) { const a = -1.2+i*.3; g.cyl([-.05, .235+Math.sin(a)*.2, Math.cos(a)*.2], .022, .022, .03, 'x', trim, 8); g.cyl([-.05, .235+Math.sin(a)*.2, -Math.cos(a)*.2], .022, .022, .03, 'x', trim, 8); } }
if (k === 'cowboy') { tube(g, [[-.01, .31, .25, .34], [-.01, .325, .26, .35], [-.01, .335, .2, .2]], 26, () => hex('#7a4a26'), true); tube(g, [[-.01, .325, .172, .172], [-.01, .42, .155, .14], [-.01, .5, .13, .07], [-.01, .51, .03, .02]], 18, t => t < .22 ? hex('#2a1a10') : hex('#8a552c'), true); }
if (k === 'hiker') { tube(g, [[0, .28, .182, .186], [0, .33, .18, .184], [-.01, .41, .15, .15], [-.01, .46, .05, .05]], 20, t => t < .3 ? hex('#e8e2d4') : hex('#2a6a5a'), true); g.cyl([-.01, .49, 0], .045, .045, .07, 'y', hex('#e8e2d4'), 12); }
if (k === 'trucker') { tube(g, [[0, .3, .178, .182], [-.01, .36, .174, .176], [-.02, .42, .13, .135], [-.02, .445, .03, .03]], 20, (t, a) => hex('#e9e4d6'), true); g.box(-.32, -.1, .3, .318, -.11, .11, hex('#b5342c')); g.box(.13, .172, .17, .25, -.145, .145, black); tube(g, [[.06, .0, .05, .06], [.07, .05, .085, .09], [.06, .1, .07, .085]], 14, () => hex('#6a4a2c'), true); }
if (k === 'mechanic')"""
i=r.index("head: m(g");r=r[:i]+r[i:].replace("if (k === 'mechanic')",hats,1)
r=r.replace("!['mechanic', 'ranger'].includes(k)","!['mechanic', 'ranger', 'astro', 'cowboy', 'hiker', 'trucker'].includes(k)").replace("k === 'mechanic' ? hex('#e0a23a') : skin","k === 'mechanic' || k === 'astro' ? hex(k === 'astro' ? '#8a9097' : '#e0a23a') : skin")
open('/home/claude/dz/room_draft.js','w').write(r)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':600,'height':760});c.route(lambda u:'127.0.0.1' not in u,fake.handle);c.route('**/room.js',lambda q:q.fulfill(body=r,content_type='text/javascript'))
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true");g.evaluate(SETTLE)
    g.add_style_tag(content='#ui,.sheet{display:none!important}');g.evaluate("""S.gx=0;if(!S.foot)door();animals=()=>{};herd.length=0;S.look=guy.yaw+2.6;S.tilt=.1;camNow=null;
camera=()=>{const asp=innerWidth/innerHeight,fov=.5,a=guy.yaw+.5,d=4.1,y=guy.y+1.0,up=[0,1,0],e=[guy.x-cx()+Math.cos(a)*d,y+.35,guy.z-cz()+Math.sin(a)*d],t=[guy.x-cx(),y-.02,guy.z-cz()];
const P=M.persp(fov,asp,.2,42000),F=V.norm(V.sub(t,e)),R=V.norm(V.cross(F,up)),U=V.cross(R,F),ty=Math.tan(fov/2);return{e,F,R,U,tx:ty*asp,ty,VP:M.mul(P,M.look(e,t,up)),P}}""")
    for k in ('mechanic','ranger','gray','neon','robot','astro','cowboy','hiker','trucker'):
        g.evaluate(f"look='{k}';S.eyes=false;camNow=null;for(let i=0;i<2;i++)render(1,.016)");g.screenshot(path=f'/home/claude/dz/img/{k}.png')
    g.set_viewport_size({'width':780,'height':1040});g.reload();g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true");g.evaluate(SETTLE);g.add_style_tag(content='#ui,.sheet{display:none!important}');g.evaluate("S.gx=0;S.cam=0;S.look=.35;camNow=null;for(let i=0;i<3;i++)render(1,.016)");g.screenshot(path='/home/claude/dz/img/drive.png')
    b.close()
