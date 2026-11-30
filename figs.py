import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,"axes.spines.right":False})
NAVY="#12355b"; TEAL="#0f766e"; ORG="#d97706"; RED="#b91c1c"; GREY="#64748b"; LIGHT="#e2e8f0"; BLUE="#2563eb"; GREEN="#16a34a"
def save(name): plt.savefig(f"images/{name}.png",dpi=170,bbox_inches="tight",facecolor="white"); plt.close()

# 1 EVRP schematic + SoC profile
rng=np.random.default_rng(7)
fig,(a,b)=plt.subplots(1,2,figsize=(13,5.2),gridspec_kw={"width_ratios":[1.15,1]})
dep=(5,5); cust=np.array([[1.5,7.5],[3,8.8],[7.5,8.5],[9,6.5],[8.6,2.4],[6.2,1.1],[2.8,2.2],[1.2,4.2]])
st=np.array([[2.1,6.3],[8.3,7.6],[4.2,1.8],[8.9,4.1]])
route=[dep,cust[7],cust[0],st[0],cust[1],cust[2],st[1],cust[3],cust[4],cust[5],cust[6],dep]
a.plot(*zip(*route),color=NAVY,lw=2,zorder=1)
a.scatter(*cust.T,s=90,c=BLUE,zorder=3,label="Customer (demand $q_i$, window $[e_i,l_i]$)")
a.scatter(*st.T,s=150,marker="s",c=ORG,zorder=3,label="Charging station $f\\in F'$")
a.scatter(*dep,s=260,marker="*",c=RED,zorder=4,label="Depot $0$")
for i,(x,y) in enumerate(cust,1): a.text(x+.18,y+.18,str(i),fontsize=9)
a.text(st[0][0]+.2,st[0][1]-.45,"S1",fontsize=9,color=ORG);a.text(st[1][0]+.2,st[1][1]-.45,"S2",fontsize=9,color=ORG)
a.set_title("An EVRP route: customers, depot, optional recharging stops",fontsize=11.5,color=NAVY)
a.set_xlim(0,10);a.set_ylim(0,10);a.set_aspect("equal");a.legend(loc="lower center",bbox_to_anchor=(.5,-.28),fontsize=8.5,frameon=False)
a.set_xticks([]);a.set_yticks([])
seq=[("0",100,None),("8",80,None),("1",62,None),("S1",40,88),("2",72,None),("3",55,None),("S2",38,82),("4",66,None),("5",50,None),("6",35,None),("7",22,None),("0",12,None)]
x=0;xs=[];ys=[];labs=[]
for lab,arr,dep_ in seq:
    xs.append(x);ys.append(arr);labs.append((x,lab))
    if dep_: 
        b.plot([x,x+.6],[arr,dep_],color=GREEN,lw=2.6);b.text(x+.3,(arr+dep_)/2+6,"recharge",color=GREEN,fontsize=8.5,ha="center")
        x+=.6;xs.append(x);ys.append(dep_)
    x+=1
# draw driving segments only between departure->next arrival
pts=[]
cur=0
for i,(lab,arr,dep_) in enumerate(seq):
    pass
import itertools
dx=0;prev=None
x=0
for i,(lab,arr,dep_) in enumerate(seq):
    if prev is not None: b.plot([prev[0],x],[prev[1],arr],color=NAVY,lw=2.2,marker="o")
    if dep_:
        b.plot(x,arr,"o",color=GREEN);prev=(x+.6,dep_);x+=.6
    else: prev=(x,arr)
    x+=1
b.axhline(10,color=RED,ls="--",lw=1.2);b.text(0,13,"reserve $y_{min}$",color=RED,fontsize=9)
x=0
for lab,arr,dep_ in seq:
    b.text(x,-9,lab,ha="center",fontsize=9)
    x+=1.6 if dep_ else 1
b.set_ylim(-14,108);b.set_ylabel("State of charge  $y$  (% of $Q$)");b.set_xticks([])
b.set_title("Battery state of charge along the route (schematic)",fontsize=11.5,color=NAVY)
save("fig-evrp-schematic")

# 2 charging function
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.6))
t=np.linspace(0,120,400)
lin=np.minimum(100,t*100/90)
def g(t):
    # piecewise linear concave charging: 0-80% fast, 80-100% slow
    return np.where(t<=48,t*80/48,np.where(t<=120,80+(t-48)*20/72,100))
a.plot(t,lin,"--",color=GREY,label="constant-rate (linear) model")
a.plot(t,g(t),color=TEAL,lw=2.5,label="nonlinear (piecewise-linear) model")
for k in [0,48,120]: a.plot(k,g(k),"o",color=ORG,zorder=3)
a.text(50,66,"breakpoints $(\\tau_k,\\,y_k)$",color=ORG,fontsize=9.5)
a.set_xlabel("charging time (min)");a.set_ylabel("state of charge (% of $Q$)");a.legend(frameon=False,fontsize=9)
a.set_title("Charging function $g(t)$ is concave in practice",color=NAVY,fontsize=11.5)
b.bar(["linear model","nonlinear\n(piecewise-linear)"],[72,108],color=[GREY,TEAL],width=.5)
b.set_ylabel("minutes to charge 20%→100%  (from curves at left)");b.set_title("Why linearisation misprices charging time",color=NAVY,fontsize=11.5)
b.text(0,74,"72 min",ha="center",fontsize=9);b.text(1,110,"108 min (taper above 80%)",ha="center",fontsize=9)
b.set_ylim(0,130)
save("fig-charging-curve")

# 3 location models: p-median / p-center / p-dispersion
rng=np.random.default_rng(3); P=rng.uniform(0,10,(46,2))
def draw(ax,sel,title,rad=None,color=TEAL):
    ax.scatter(*P.T,s=16,c="#94a3b8")
    ax.scatter(*P[sel].T,s=170,marker="s",c=color,zorder=3)
    if rad:
        for s in sel: ax.add_patch(Circle(P[s],rad,fill=False,ec=color,lw=1.4,alpha=.8))
    ax.set_title(title,fontsize=11,color=NAVY);ax.set_xticks([]);ax.set_yticks([]);ax.set_aspect("equal");ax.set_xlim(-.5,10.5);ax.set_ylim(-.5,10.5)
fig,ax=plt.subplots(1,3,figsize=(14,4.8))
# greedy p-median-ish: kmeans-like
from itertools import product
def kmeans_sel(k):
    C=P[rng.choice(len(P),k,replace=False)].copy()
    for _ in range(25):
        d=((P[:,None]-C[None])**2).sum(2);l=d.argmin(1)
        for j in range(k):
            if (l==j).any(): C[j]=P[l==j].mean(0)
    return np.array([((P-c)**2).sum(1).argmin() for c in C])
sel_med=kmeans_sel(5)
# p-center via farthest first
sel=[0]
for _ in range(4):
    d=np.min(((P[:,None]-P[sel][None])**2).sum(2),axis=1);sel.append(int(d.argmax()))
rc=np.sqrt(np.min(((P[:,None]-P[sel][None])**2).sum(2),axis=1).max())
# dispersion: maximise min pairwise via farthest-first from far corner points
sel_d=[int(np.argmin(P.sum(1)))]
for _ in range(4):
    d=np.min(((P[:,None]-P[sel_d][None])**2).sum(2),axis=1);sel_d.append(int(d.argmax()))
md=min(np.linalg.norm(P[i]-P[j]) for i in sel_d for j in sel_d if i<j)
draw(ax[0],sel_med,"p-median  (minimise Σ distance), p = 5\nfacilities sit inside demand clusters",color=BLUE)
draw(ax[1],sel,"p-center  (minimise max distance)\ncovering radius shown",rad=rc,color=TEAL)
draw(ax[2],sel_d,"p-dispersion  (maximise min facility gap)\nfacilities pushed apart",color=ORG)
for i,j in [(a,b) for a in sel_d for b in sel_d if a<b]:
    ax[2].plot(*zip(P[i],P[j]),color=ORG,lw=.7,alpha=.45)
save("fig-location-models")

# 4 r-gathering
rng=np.random.default_rng(11)
C=np.vstack([rng.normal([2.5,7],0.9,(9,2)),rng.normal([7.5,7.5],0.8,(6,2)),rng.normal([5,2],1.0,(8,2)),rng.normal([9,2.2],0.5,(2,2))])
F=np.array([[2.5,6.5],[7.2,7.8],[5,2.4],[9.2,2.5],[5,5],[0.8,3]])
fig,ax=plt.subplots(1,2,figsize=(13,5))
for k,(ttl,open_) in enumerate([("Uncapacitated assignment: nearest facility\n(one facility serves only 2 customers)",[0,1,2,3]),("r-gathering with r = 5: every open facility\nmust serve ≥ 5 customers",[0,1,2])]):
    a=ax[k];a.scatter(*F.T,s=90,marker="s",c="#cbd5e1",zorder=2,ec=GREY)
    a.scatter(*F[open_].T,s=190,marker="s",c=TEAL,zorder=3)
    cols=[BLUE,ORG,GREEN,RED]
    d=((C[:,None]-F[open_][None])**2).sum(2);lab=d.argmin(1)
    for i,c in enumerate(C):
        j=lab[i];a.plot([c[0],F[open_][j][0]],[c[1],F[open_][j][1]],color=cols[j%4],lw=.8,alpha=.7)
    a.scatter(*C.T,s=26,c=[cols[j%4] for j in lab],zorder=4)
    a.set_title(ttl,fontsize=11,color=NAVY);a.set_xticks([]);a.set_yticks([]);a.set_aspect("equal");a.set_xlim(-.5,10.5);a.set_ylim(0,10)
save("fig-r-gathering")

# 5 pipeline architecture (boxes)
fig,ax=plt.subplots(figsize=(14,4.6));ax.axis("off");ax.set_xlim(0,14);ax.set_ylim(0,5)
stages=[("1 Catalogue","registry +\nsources.json"),("2 Licence gate","verified /\nmanual_review"),("3 Acquire","adapter →\nstaging"),("4 Integrity","archive safety,\nSHA-256"),("5 Parse","format\nparsers"),("6 Validate","schema +\nsemantic checks"),("7 Report","JSON · CSV · MD\n+ run logs"),("8 PR & merge","reviewed\npromotion")]
cols=[NAVY,ORG,TEAL,TEAL,BLUE,BLUE,GREY,GREEN]
for i,(t,s) in enumerate(stages):
    x=.25+i*1.7
    ax.add_patch(FancyBboxPatch((x,1.6),1.5,2.2,boxstyle="round,pad=0.04,rounding_size=0.15",fc=cols[i],ec="none"))
    ax.text(x+.75,3.2,t,color="white",ha="center",fontsize=9.6,weight="bold");ax.text(x+.75,2.3,s,color="white",ha="center",fontsize=8.6)
    if i<7: ax.annotate("",(x+1.68,2.7),(x+1.52,2.7),arrowprops=dict(arrowstyle="-|>",color=GREY,lw=1.4))
ax.text(7,4.6,"EVRP Benchmark Datasets — evidence-gated ingestion lifecycle",ha="center",fontsize=13,color=NAVY,weight="bold")
ax.text(7,.75,"A dataset count advances only when the evidence for the next gate exists  ·  runs on ephemeral GitHub-hosted runners",ha="center",fontsize=10,color=GREY)
save("fig-lifecycle")

# 6 corpus status
import csv
ds=[("EVRP-001","Mavrovouniotis E-CVRP",17,24),("EVRP-002","Schneider–Goeke EVRPTW",92,92),("EVRP-003","Montoya nonlinear",0,120),("EVRP-004","Froger cap. stations",0,240),("EVRP-006","Felipe GVRP-MTPR",0,41),("EVRP-007","Akbay 2E-EVRP",0,3000),("EVRP-011","EVRPBTW-USUT",0,60),("EVRP-014","EV–drone",0,128)]
fig,a=plt.subplots(figsize=(11,4.8))
names=[f"{d[0]}  {d[1]}" for d in ds];loc=[d[2] for d in ds];pub=[d[3] for d in ds]
yy=np.arange(len(ds))
a.barh(yy,np.maximum(pub,1),color=LIGHT,label="published / expected instances (log scale)")
a.barh(yy,np.maximum(loc,0.0001),color=TEAL,label="locally ingested + parser-validated")
a.set_xscale("log");a.set_yticks(yy);a.set_yticklabels(names);a.invert_yaxis();a.set_xlim(.8,6000)
for i,(l,p) in enumerate(zip(loc,pub)): a.text(max(p,1)*1.12,i,f"{l} / {p}",va="center",fontsize=9,color=NAVY)
a.legend(frameon=False,fontsize=9,loc="lower right");a.set_title("Catalogue coverage vs. locally validated instances (subset of the 15 collections)",color=NAVY,fontsize=11.5)
save("fig-corpus-status")

# 7 reality scorecard radar
cats=["Provenance &\nlicence","Parser\ncoverage","Semantic\nvalidation","Acquisition\nautomation","Solver\nbenchmarking","Scale\nrealism","Industry\nconnection"]
vals=[4,2,1.5,2.5,0.5,1,1.5]
ang=np.linspace(0,2*np.pi,len(cats),endpoint=False).tolist();ang+=ang[:1];v=vals+vals[:1]
fig=plt.figure(figsize=(6.6,6.2));a=plt.subplot(111,polar=True)
a.plot(ang,v,color=TEAL,lw=2.2);a.fill(ang,v,color=TEAL,alpha=.25)
a.set_xticks(ang[:-1]);a.set_xticklabels(cats,fontsize=9);a.set_ylim(0,5);a.set_yticks([1,2,3,4,5]);a.set_yticklabels(["1","2","3","4","5"],fontsize=8,color=GREY)
a.set_title("Maturity self-assessment (0–5, author judgement)",color=NAVY,fontsize=11.5,pad=22)
save("fig-reality-scorecard")

# 8 dark store dispersion + gathering illustration with EV radius
rng=np.random.default_rng(21)
D=np.vstack([rng.normal([3,3],1,(60,2)),rng.normal([7,6.5],1.2,(80,2)),rng.normal([3.5,8],.9,(40,2))])
S=np.array([[3,3],[7,6.5],[3.5,8.2],[6.2,2.2]])
fig,a=plt.subplots(figsize=(7.6,6.4))
a.scatter(*D.T,s=9,c="#94a3b8",label="order demand points")
a.scatter(*S.T,s=200,marker="s",c=ORG,zorder=3,label="dark stores (opened)")
for s in S: a.add_patch(Circle(s,2.1,fill=False,ec=ORG,lw=1.3,alpha=.8))
for i in range(4):
    for j in range(i+1,4): a.plot(*zip(S[i],S[j]),color=NAVY,lw=.7,ls=":")
a.text(5.0,.5,"dotted: pairwise gaps ≥ δ (anti-cannibalisation, p-dispersion)\ncircles: delivery radius R (coverage/p-center)\neach store needs ≥ r orders/day (r-gathering)",fontsize=8.6,color=NAVY,ha="center")
a.set_xlim(0,10);a.set_ylim(-.8,10);a.set_aspect("equal");a.set_xticks([]);a.set_yticks([]);a.legend(frameon=False,fontsize=9,loc="upper left")
a.set_title("Dark-store network design: three constraints at once",color=NAVY,fontsize=11.5)
save("fig-darkstore-design")
print("ok")
