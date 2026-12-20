import http.server,threading,functools,base64,json
from playwright.sync_api import sync_playwright
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8457),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/mdl'));threading.Thread(target=s.serve_forever,daemon=True).start()
J='''async()=>{const g=await new Promise(k=>new THREE.GLTFLoader().load('tps-demo/player/model/player.glb',k));g.scene.updateMatrixWorld(true);const M=[];g.scene.traverse(o=>{if(o.isMesh)M.push(o)});
const bones=M[0].skeleton.bones,inv=M[0].skeleton.boneInverses,used=new Map(),V=[],I=[[],[]];const ok=M.every(m=>m.isSkinnedMesh&&m.skeleton.bones.length===bones.length);
let base=0;for(const m of M){const a=m.geometry.attributes,B=m.bindMatrix,nm=new THREE.Matrix3().getNormalMatrix(B),p=new THREE.Vector3(),n=new THREE.Vector3(),sb=m.skeleton.bones.map(b=>bones.findIndex(q=>q.name===b.name)),same=m.skeleton.boneInverses.every((q,i)=>q.elements.every((e,j)=>Math.abs(e-inv[sb[i]].elements[j])<1e-3));if(!same)throw new Error('inverse differs '+m.name);
 for(let i=0;i<a.position.count;i++){p.fromBufferAttribute(a.position,i).applyMatrix4(B);n.fromBufferAttribute(a.normal,i).applyMatrix3(nm).normalize();let w=[0,1,2,3].map(k=>[sb[a.skinIndex.array[i*a.skinIndex.itemSize+k]],(a.skinWeight.getX?[a.skinWeight.getX(i),a.skinWeight.getY(i),a.skinWeight.getZ(i),a.skinWeight.getW(i)]:[])[k]]).sort((x,y)=>y[1]-x[1]).slice(0,3);const t=w.reduce((q,x)=>q+x[1],0)||1;w=w.map(x=>[x[1]/t>.02?x[0]:w[0][0],x[1]/t]);w.forEach(x=>{if(!used.has(x[0]))used.set(x[0],used.size)});V.push([p.x,p.y,p.z,n.x,n.y,n.z,a.uv.getX(i),a.uv.getY(i),w.map(x=>used.get(x[0])),w.map(x=>x[1])])}
 const ix=m.geometry.index.array,L=I[m.material.name==='robotemitter'?1:0];for(const q of ix)L.push(q+base);base+=a.position.count}
const ul=[...used.keys()],head=bones.findIndex(b=>b.name==='head.001'||b.name==='head001'),hb=bones[head],isH=b=>{for(;b;b=b.parent)if(b===hb)return 1;return 0},heads=ul.map(i=>isH(bones[i]));
const mx=new THREE.AnimationMixer(g.scene),T=new THREE.Matrix4(),hips=bones.find(b=>b.name==='hips'),out={},P=new THREE.Vector3();
for(const[k,nm,n,D]of[['idle','Idle-cycle',75,15],['walk','walking_nogun-cycle',30,1.25],['run','running_nogun-cycle',20,.8333]]){mx.stopAllAction();const c=g.animations.find(a=>a.name===nm);mx.clipAction(c).play();const F=[],H=[],pos=[];
 const at=t=>{mx.setTime(Math.min(t,c.duration-1e-4));g.scene.updateMatrixWorld(true)};at(0);const p0=hips.getWorldPosition(new THREE.Vector3());at(c.duration-1e-4);const p1=hips.getWorldPosition(new THREE.Vector3());const a0=p0.clone();
 for(let f=0;f<n;f++){at(f/n*c.duration);const q=f/n,dx=p0.x+(p1.x-p0.x)*q,dz=p0.z+(p1.z-p0.z)*q;for(const i of ul){T.multiplyMatrices(bones[i].matrixWorld,inv[i]);const e=T.elements;F.push(e[0],e[1],e[2],e[4],e[5],e[6],e[8],e[9],e[10],e[12]-dx,e[13],e[14]-dz)}hb.getWorldPosition(P);H.push(P.x-dx,P.y,P.z-dz)}
 out[k]={n,dur:c.duration,F,H,move:[p1.x-p0.x,p1.z-p0.z]}}
return{V,I,out,heads,names:ul.map(i=>bones[i].name),ok}}'''
import numpy as np
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.route('**/three.js',lambda r:r.fulfill(path='/home/claude/ab/t/three-all.js'));g.goto('http://127.0.0.1:8457/v.html');r=g.evaluate(J);b.close()
V=r['V'];n=len(V);A=r['out'];B=len(r['names']);print(n,[len(x)//3 for x in r['I']],B,r['ok'],{k:(v['n'],v['dur'],v['move']) for k,v in A.items()},np.abs(np.array(A['run']['F'])).max())
pos=np.array([v[:3] for v in V],'f4');nor=np.array([v[3:6] for v in V]);uv=np.array([v[6:8] for v in V]);bi=np.array([v[8] for v in V],'u1');bw=np.array([v[9] for v in V]);bw=np.round(bw*255);bw[:,0]+=255-bw.sum(1)
print(pos.min(0),pos.max(0),uv.min(0),uv.max(0))
parts=[('pos','i2',np.round(pos*12000).clip(-32767,32767).astype('<i2')),('nor','i1',np.round(nor*127).astype('i1')),('uv','u2',np.round(uv.clip(0,1)*65535).astype('<u2')),('bi','u1',bi),('bw','u1',bw.astype('u1')),('ix','u2',np.array(r['I'][0]+r['I'][1],'<u2'))]
for k,v in A.items(): parts+=[(k,'i2',np.round(np.array(v['F'])*8000).clip(-32767,32767).astype('<i2')),(k+'H','f4',np.array(v['H'],'<f4'))]
h=dict(n=n,body=len(r['I'][0]),glow=len(r['I'][1]),bones=B,heads=r['heads'],ps=1/12000,ms=1/8000,anim={k:dict(n=v['n'],dur=v['dur'],move=v['move']) for k,v in A.items()},at={})
buf=b''
for nme,t,a in parts:
    while len(buf)%4: buf+=b'\0'
    h['at'][nme]=[len(buf),int(a.size),t];buf+=a.tobytes()
H=json.dumps(h).encode();H+=b' '*((4-len(H)%4)%4)
open('bot.bin','wb').write(len(H).to_bytes(4,'little')+H+buf);print(len(buf))
json.dump(r['names'],open('bones.json','w'))
