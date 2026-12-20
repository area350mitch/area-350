import http.server,threading,functools,base64
from playwright.sync_api import sync_playwright
from PIL import Image
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8456),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/mdl'));threading.Thread(target=s.serve_forever,daemon=True).start()
J='''async()=>{const L=u=>new Promise(k=>new THREE.TextureLoader().load(u,t=>{t.flipY=false;k(t)})),g=await new Promise(k=>new THREE.GLTFLoader().load('tps-demo/player/model/player.glb',k));window.g=g;const orm=await L('bot-orm.jpg'),nor=await L('bot-nor.jpg');window.T={};for(const n of ['chrome','neon','stealth','rescue','army','copper']){T[n]=await L('bot-'+n+'.jpg');T[n].encoding=THREE.sRGBEncoding}
window.body=new THREE.MeshStandardMaterial({map:T.chrome,roughnessMap:orm,metalnessMap:orm,aoMap:orm,normalMap:nor,roughness:1,metalness:.75,skinning:true});window.glow=new THREE.MeshBasicMaterial({color:0x66f0ff,skinning:true});g.scene.traverse(o=>{if(o.isMesh){o.frustumCulled=false;o.geometry.setAttribute('uv2',o.geometry.attributes.uv);o.material=o.material.name==='robotemitter'?glow:body}});
const s=window.s=new THREE.Scene();s.background=new THREE.Color(0x0d0b1e);s.add(g.scene);s.add(new THREE.HemisphereLight(0xcfe0ff,0x35284f,1.4));const k=new THREE.DirectionalLight(0xfff0dd,2.6);k.position.set(-2,3,3);s.add(k);const r=new THREE.DirectionalLight(0x9a6bff,4);r.position.set(3,2,-3);s.add(r);const f=new THREE.DirectionalLight(0x3be0ff,1.6);f.position.set(-3,1,-1);s.add(f);
const pm=new THREE.PMREMGenerator(rr),es=new THREE.Scene();es.background=new THREE.Color(0x222236);for(const[x,y,z,c]of[[-3,3,3,0xffffff],[3,2,-2,0x9a6bff],[-3,0,-2,0x3be0ff],[0,4,0,0xffffff]]){const m=new THREE.Mesh(new THREE.BoxGeometry(2,2,.2),new THREE.MeshBasicMaterial({color:c}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)}s.environment=pm.fromScene(es).texture;
window.mix=new THREE.AnimationMixer(g.scene);window.pose=(an,t,tex,ang,head,gl)=>{mix.stopAllAction();mix.clipAction(g.animations.find(a=>a.name===an)).play();mix.setTime(t);body.map=T[tex];glow.color.set(gl||0x66f0ff);const c=new THREE.PerspectiveCamera(28,400/520,.05,50),R=head?1.5:4.3,y=head?1.62:.98;c.position.set(Math.sin(ang)*R,y+.12,Math.cos(ang)*R);c.lookAt(0,y,0);rr.render(s,c);return rr.domElement.toDataURL()}
return g.animations.filter(a=>/Idle-cycle|nogun|eyes/.test(a.name)).map(a=>[a.name,a.duration])}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.on('console',lambda m:print(m.text[:200]) if m.type=='error' else 0);g.route('**/three.js',lambda r:r.fulfill(path='/home/claude/ab/t/three-all.js'));g.goto('http://127.0.0.1:8456/v.html');print(g.evaluate(J))
    S=[('Idle-cycle',.3,k,.4,False,c) for k,c in(('neon',0x35f2ff),('chrome',0x66d8ff),('stealth',0x39ff9a),('rescue',0xffe066),('army',0xffc04a),('copper',0x3fffe0))]
    i=Image.new('RGB',(3*400,1180))
    for n,a in enumerate(S): open('/tmp/q.png','wb').write(base64.b64decode(g.evaluate('a=>pose(...a)',list(a)).split(',')[1]));i.paste(Image.open('/tmp/q.png').convert('RGB'),(n%3*400,n//3*590))
    i.save('/tmp/v2.png');b.close()
