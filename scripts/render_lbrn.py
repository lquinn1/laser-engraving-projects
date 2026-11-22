# SPDX-License-Identifier: MIT
"""Render a LightBurn .lbrn2 file to a PNG preview and print each layer's size.

Usage:  python3 scripts/render_lbrn.py project.lbrn2 preview.png
Needs numpy and matplotlib. Colors: red = layer C00, black = C02, blue = C03, gray = others.
"""
import xml.etree.ElementTree as ET, re, sys, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
src, out = sys.argv[1], sys.argv[2]
r = ET.parse(src).getroot()
VL, PL = {}, {}
def parse_verts(txt):
    vs=[]
    for chunk in txt.split('V')[1:]:
        m=re.match(r'\s*([-\d.e]+)\s+([-\d.e]+)(.*)', chunk); x,y=float(m.group(1)),float(m.group(2)); rest=m.group(3)
        def g(k):
            mm=re.search(k+r'([-\d.e]+)', rest); return float(mm.group(1)) if mm else None
        c0=(g('c0x'),g('c0y')); c1=(g('c1x'),g('c1y'))
        vs.append(((x,y), c0 if c0[1] is not None else None, c1 if c1[1] is not None else None))
    return vs
def parse_prims(txt):
    return [(t,int(a),int(b)) for t,a,b in re.findall(r'([LB])(\d+)\s+(\d+)', txt)]
def bez(p0,p1,p2,p3,n=16):
    t=np.linspace(0,1,n)[:,None]; P=[np.array(p) for p in (p0,p1,p2,p3)]
    return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t**2*P[2]+t**3*P[3]
cols={'0':'red','2':'black','3':'blue'}
segs=[]
def handle(s, parentX=np.eye(3), layer=None):
    xf=s.find('XForm'); X=np.eye(3)
    if xf is not None:
        a,b,c,d,e,f=map(float,xf.text.split()); X=np.array([[a,c,e],[b,d,f],[0,0,1]])
    X=parentX@X; layer=s.attrib.get('CutIndex',layer)
    t=s.attrib.get('Type')
    if t=='Text':
        bp=s.find('BackupPath'); 
        if bp is not None: handle(bp, parentX, layer)
        return
    if t=='Group':
        for ch in s.find('Children'): handle(ch, X, layer)
        return
    vl=s.find('VertList'); pl=s.find('PrimList')
    vid=s.attrib.get('VertID'); pid=s.attrib.get('PrimID')
    if vl is not None:
        verts=parse_verts(vl.text)
        if vid: VL[vid]=verts
    else: verts=VL[vid]
    if pl is not None:
        prims=parse_prims(pl.text) if pl.text else []
        if pid: PL[pid]=prims
    else: prims=PL.get(pid,[])
    if not prims and t=='Path': prims=[('L',i,i+1) for i in range(len(verts)-1)]
    for typ,i,j in prims:
        p0,c0,_=verts[i]; p3,_,c1=verts[j]
        pts=bez(p0,c0 or p0,c1 or p3,p3) if typ=='B' else np.array([p0,p3])
        pts=(X@np.c_[pts,np.ones(len(pts))].T).T[:,:2]
        segs.append((layer,pts))
for s in r.findall('Shape'): handle(s)
allp=np.vstack([p for _,p in segs])
for L in sorted(set(l for l,_ in segs)):
    P=np.vstack([p for l,p in segs if l==L]); print('layer',L,'bbox x %.1f-%.1f y %.1f-%.1f'%(P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()))
fig,ax=plt.subplots(figsize=(8,8*(np.ptp(allp[:,1])/np.ptp(allp[:,0]))))
for l,p in segs: ax.plot(p[:,0],p[:,1],color=cols.get(l,'gray'),lw=0.8)
ax.set_aspect('equal'); ax.axis('off'); plt.savefig(out,dpi=130,bbox_inches='tight',facecolor='white')
