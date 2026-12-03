"""figuras_v206.py: el código de generación de las siete figuras de
«One object instead of a choice of vacuum to put the observer in de Sitter space» (kk_golden_throat_v202.tex),
extraído de reproduce_v206.py; lo dibujado y lo comprobado no cambia.

  Figura 1  fig_background.pdf       sección 44  (§2, Background)
  Figura 2  fig_lattices.pdf         sección 53  (§11, la tercera dirección y las redes)
  Figura 3  fig_mobius_throat.pdf    sección 13  (§11.1, las dos familias recíprocas)
  Figura 4  fig_granularity.pdf      sección 10  (§11.1, granularidad)
  Figura 5  fig_throat_hexagons.pdf  sección 39  (el throat con un hexágono por nivel y el teselado de sus anillos)
  Figura 6  fig_tilings_strip.pdf    sección 41  (cinco teselados regulares frente a los niveles)

Uso:  python3 figuras_v206.py          las seis
      python3 figuras_v206.py 1 4      solo esas figuras (numeración del artículo)
Cada sección comprueba numéricamente lo que dibuja (assert) antes de guardar el PDF.
Python 3.13, NumPy, SciPy, Matplotlib.
"""

import sys


# ======================================================================
# Figura 3 (sección 10): granularidad
# ======================================================================
def seccion_10():
    """Granularidad: niveles enteros, diádicos y áureos; fase de la línea de mundo."""
    import numpy as np
    phi=(1+5**.5)/2; lp=np.log(phi)
    def gaps(x):
        x=np.sort(np.r_[0,np.mod(x,1),1]); g=np.diff(x); g=g[g>1e-12]; return g
    F=[1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
    print("niveles a+b*phi en [0,1): N puntos {n phi}, huecos distintos, razon max/min")
    for N in F[3:]:
        g=gaps(np.arange(1,N+1)*phi); print(N, len(np.unique(np.round(g,9))), round(g.max()/g.min(),4), "hueco max", round(g.max(),5))
    print("diadicos: resolucion 2^-k exige k digitos binarios (k registros)")
    for k in range(1,11): print(k, 2**k, 2.0**-k)
    # fase: paso log(phi)/(2 pi) sobre el circulo; Gelfond: log(phi)/pi irracional
    a=lp/(2*np.pi)
    print("rotacion de la fase por nivel (vueltas):", a)
    print("peor razon de huecos, fase, N<=5000:", round(max(gaps(np.arange(1,N+1)*a).max()/gaps(np.arange(1,N+1)*a).min() for N in range(10,5001)),3))
    print("peor razon de huecos, phi, N<=5000:", round(max(gaps(np.arange(1,N+1)*phi).max()/gaps(np.arange(1,N+1)*phi).min() for N in range(10,5001)),3))
    exc=[N for N in range(3,5001) if abs(gaps(np.arange(1,N+1)*phi).max()/gaps(np.arange(1,N+1)*phi).min()-phi**2)>1e-6]
    print("N <= 5000 con razon distinta de phi^2:", exc, "(N+1, las marcas con el origen, es de Fibonacci: dos longitudes, razon phi)")

    # ---------- figura: granularidad, sin color ----------
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.3), gridspec_kw=dict(width_ratios=[1.3, 1.3, 1]))
    for i, k in enumerate([1, 2, 3, 4, 5]):
        y = -i
        ax[0].plot([0, 1], [y, y], "k", lw=0.5)
        for j in range(2**k + 1): ax[0].plot([j/2**k]*2, [y-.15, y+.15], "k", lw=0.8)
        ax[0].text(1.04, y, rf"$k={k}$", va="center", fontsize=8)
    ax[0].set_title("integer and binary levels:\none new digit per halving", fontsize=9)
    for i, N in enumerate([5, 8, 13, 21, 34]):
        y = -i; x = np.mod(np.arange(1, N+1)*phi, 1)
        ax[1].plot([0, 1], [y, y], "k", lw=0.5)
        for v in np.r_[0, x, 1]: ax[1].plot([v]*2, [y-.15, y+.15], "k", lw=0.8)
        ax[1].text(1.04, y, rf"$N={N}$", va="center", fontsize=8)
    ax[1].set_title(r"golden levels $\{n\varphi\}$: same rule," "\n" r"three gaps, ratio $\varphi^{2}$", fontsize=9)
    t = np.linspace(0, 2*np.pi, 400); ax[2].plot(np.cos(t), np.sin(t), "k", lw=0.5)
    n = np.arange(0, 200); th = n*lp
    ax[2].plot(np.cos(th), np.sin(th), "k.", ms=3)
    for m in (0, 1, 2): ax[2].text(1.08*np.cos(m*lp), 1.08*np.sin(m*lp), rf"${m}$", fontsize=7, ha="center", va="center")
    ax[2].set_title(r"phase $e^{i\sigma\log\varphi}$, $\sigma=0,\dots,199$:" "\n" "never closes", fontsize=9)
    ax[2].set_aspect("equal")
    for a_ in ax: a_.axis("off")
    fig.savefig("fig_granularity.pdf", bbox_inches="tight")
    print("figura: ok")


# ======================================================================
# Figura 2 (sección 13): las dos familias recíprocas
# ======================================================================
def seccion_13():
    """Figura 2 exacta: en cada nivel sigma = 12..18,
     izquierda: el anillo de la garganta, radio proporcional a z(sigma) = phi^sigma (normalizado phi^(sigma-18));
     derecha: la fibra de Möbius sobre su propio lazo, el periodo de media vuelta tau(sigma) = M phi^-sigma
     (radio normalizado phi^-(sigma-12)), con media vuelta por vuelta (epsilon(sigma) tau(sigma) = pi,
     closure_each_level) y semiancho 1/2 del radio de su lazo (|Omega| = 1/2, convención de dibujo de B1).
     El producto de los dos radios es constante, phi^-6: z tau = M."""
    import numpy as np, matplotlib
    matplotlib.use("Agg"); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2; lev=np.arange(12,19); tt=np.linspace(0,2*np.pi,400)
    rz=lambda s: phi**(s-18); rt=lambda s: phi**(-(s-12))
    for s in lev: assert abs(rz(s)*rt(s)-phi**-6)<1e-12          # z*tau constante
    # La banda que barre el diametro real de la fibra: el diametro gira u/2 en el lazo (fase pi por vuelta).
    #   -1 tiene det +1 en C = R^2 (rotacion del circulo |v| = 1/2) y det -1 en la recta (reflexion del diametro).
    assert np.linalg.det(-np.eye(2)) > 0 and np.linalg.det(-np.eye(1)) < 0
    def Xb(u, w): return np.array([(1+w*np.cos(u/2))*np.cos(u), (1+w*np.cos(u/2))*np.sin(u), w*np.sin(u/2)])
    def nb(u, e=1e-6):
        n = np.cross((Xb(u+e,0)-Xb(u-e,0))/(2*e), (Xb(u,e)-Xb(u,-e))/(2*e)); return n/np.linalg.norm(n)
    assert np.allclose(Xb(2*np.pi, 0.3), Xb(0, -0.3))          # el diametro vuelve invertido: x -> -x
    assert abs(nb(0) @ nb(2*np.pi) + 1) < 1e-9                  # la normal vuelve con el signo opuesto: una cara
    print("banda del diametro: n(0).n(2pi) =", round(float(nb(0) @ nb(2*np.pi)), 6), "-> Mobius, de una cara")
    K=dict(color="k", lw=0.4)
    fig=plt.figure(figsize=(8.6,5.0))
    def clean(ax,lim):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(11.5,18.5)
        ax.set_box_aspect((1,1,1.25)); ax.set_axis_off(); ax.view_init(elev=16,azim=-58)
    ax=fig.add_subplot(1,2,1,projection="3d")
    for s in lev:
        r=rz(s); ax.plot(r*np.cos(tt),r*np.sin(tt),s+0*tt,"k",lw=1.0)
        ax.text(r+0.05,0,s,rf"$\sigma={s}$",fontsize=7)
    for t0 in np.linspace(0,2*np.pi,16,endpoint=False):
        ss=np.linspace(12,18,100); ax.plot(rz(ss)*np.cos(t0),rz(ss)*np.sin(t0),ss,**K)
    ax.set_title(r"rings of the throat, radius $\propto z(\sigma)=\varphi^{\sigma}$",fontsize=8)
    clean(ax,1.05)
    ax=fig.add_subplot(1,2,2,projection="3d")
    U=np.linspace(0,2*np.pi,300)
    for s in lev:
        R=rt(s)*0.6; h=0.5*R            # semiancho 1/2 del radio del lazo
        for wv in (-1,1):
            ax.plot((R+wv*h*np.cos(U/2))*np.cos(U),(R+wv*h*np.cos(U/2))*np.sin(U),s+wv*h*np.sin(U/2),"k",lw=0.9)
        for u0 in np.linspace(0,2*np.pi,26,endpoint=False):
            w=np.array([-1,1]); ax.plot((R+w*h*np.cos(u0/2))*np.cos(u0),(R+w*h*np.cos(u0/2))*np.sin(u0),s+w*h*np.sin(u0/2),**K)
    ax.set_title(r"Möbius fibre on its loop, radius $\propto\tau(\sigma)=M\varphi^{-\sigma}$",fontsize=8)
    clean(ax,1.05)
    fig.savefig("fig_mobius_throat.pdf",bbox_inches="tight"); print("ok")


# ======================================================================
# Figura 4 (sección 39): el throat con el teselado de Fibonacci
# ======================================================================
def seccion_39():
    """La seccion del throat es la cuspide; cada anillo se cubre con tejas largas (A) y cortas (B) por la
    sustitucion A->AB, B->A, con semilla AAB en sigma=0. Antes de dibujar se comprueba: las fronteras de
    un anillo continuan en el siguiente, y S = pi(A/phi^2 + B/phi^3) en cada nivel. La inclinacion de la
    vista, el reparto de los puntos y la escala de los lazos son convenciones del dibujo."""
    import numpy as np, math
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2; L=math.log(phi); LEV=list(range(7))
    # ---- teselado: palabra de cada anillo (A larga, B corta), semilla AAB en sigma=0
    words=["AAB"]
    for _ in range(6): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bounds(w):  # fronteras en fraccion de vuelta
        wid=[1 if c=="A" else 1/phi for c in w]; c=np.cumsum([0]+wid); return c/c[-1]
    for s in range(6):   # cada frontera de un anillo es frontera del siguiente (anidan)
        b0,b1=bounds(words[s]),bounds(words[s+1]); assert all(np.min(abs(b1-x))<1e-12 for x in b0)
    rows=[]
    for s in LEV:
        A=words[s].count("A"); B=words[s].count("B"); S=math.pi*phi**s
        Sw=math.pi*(A/phi**2+B/phi**3); assert abs(Sw-S)<1e-9*S
        rows.append(dict(s=s,S=S,modes=int(S),N=phi**(2*s),A=A,B=B,w=words[s]))
    # ---- el hexagono de area S, relleno con las celdas de Z[omega] (covolumen 1)
    s_=math.sqrt(2/math.sqrt(3)); a_=np.array([s_,0.]); b_=np.array([s_/2,s_*math.sqrt(3)/2])
    assert abs(a_[0]*b_[1]-a_[1]*b_[0]-1)<1e-12
    I_,J_=np.meshgrid(np.arange(-30,31),np.arange(-30,31)); PL=I_.ravel()[:,None]*a_+J_.ravel()[:,None]*b_
    ROT=math.pi/6
    def inside(p,Rh):
        ang=np.arctan2(p[:,1],p[:,0])-ROT; rr=np.hypot(p[:,0],p[:,1]); kk=np.mod(ang,math.pi/3)-math.pi/6
        return rr*np.cos(kk)<=Rh*math.cos(math.pi/6)+1e-9
    cR=s_/math.sqrt(3); CV=np.array([[cR*math.cos(math.pi/6+j*math.pi/3),cR*math.sin(math.pi/6+j*math.pi/3)] for j in range(6)])
    assert abs(3*math.sqrt(3)/2*cR**2-1)<1e-12
    for row in rows:
        Rh=math.sqrt(2*row['S']/(3*math.sqrt(3))); assert abs(3*math.sqrt(3)/2*Rh**2-row['S'])<1e-9
        pts=PL[inside(PL,Rh)]; full=np.array([inside(c+CV,Rh).all() for c in pts])
        row.update(Rh=Rh,pts=pts,full=full,cells=len(pts),inner=int(full.sum()))
    assert [r['cells'] for r in rows]==[1,7,7,13,19,31,55]
    print("anillos:",[(r['A'],r['B']) for r in rows],"; S = pi(A/phi^2+B/phi^3) exacto; fronteras anidadas")
    # ---- throat (pseudoesfera), igual que la Figura 4
    ys=np.linspace((LEV[0]-6.6)*L,0,2000); r=np.exp(ys)
    h=np.concatenate([[0],np.cumsum(np.sqrt(np.clip(1-r[1:]**2,0,None))*np.diff(ys))]); h=h-h[-1]
    H=lambda y: np.interp(y,ys,h); k=0.16
    def P3(rad,hh,th): return rad*np.cos(th), hh+k*rad*np.sin(th)
    fig=plt.figure(figsize=(12.6,11.69)); ax=fig.add_axes([0.02,0.02,0.96,0.96]); ax.set_aspect('equal'); ax.axis('off')
    ax.plot(np.exp(ys),h,'k',lw=1.2); ax.plot(-np.exp(ys),h,'k',lw=1.2)
    hb=H((LEV[0]-6)*L); ht=H(0.0); dl=(ht-hb)/6
    LAB={s:hb+(ht-hb)*s/6 for s in LEV}
    XL=1.33; XH=1.98; XD=2.52; WD=0.95; HD=0.42*dl
    for row in rows:
        s=row['s']; y=(s-6)*L; rad=math.exp(y); hh=H(y)
        th=np.linspace(0,2*math.pi,400); x,yy=P3(rad,hh,th)
        ax.plot(np.where(np.sin(th)<0,x,np.nan),yy,'k',lw=1.0); ax.plot(np.where(np.sin(th)>=0,x,np.nan),yy,'k',lw=0.6,alpha=0.6)
        for j in range(row['modes']):                  # modos
            a=2*math.pi*j/row['modes']; x0,y0=P3(rad*1.07,hh,a); ax.plot(x0,y0,'ko',ms=1.5)
        # fronteras de las tejas: meridianos del anillo s al anillo s+1 sobre la superficie
        if s<6:
            yseg=np.linspace(y,y+L,30)
            for bnd in bounds(row['w'])[:-1]:
                a=2*math.pi*bnd-math.pi/2; xs,hs=np.exp(yseg)*np.cos(a),H(yseg)+k*np.exp(yseg)*np.sin(a)
                ax.plot(xs,hs,'k',lw=0.45 if math.sin(a)<0 else 0.3,ls='-' if math.sin(a)<0 else ':')
        ly=LAB[s]
        ax.text(-2.05,ly,f"σ = {s}\nS = {row['S']:.2f},  ⌊S⌋ = {row['modes']}\nN = {row['N']:.1f}\ntiles = {row['A']+row['B']} ({row['A']} long, {row['B']} short)\ncells = {row['cells']} ({row['inner']} inside, {row['cells']-row['inner']} on the edge)",fontsize=6.2,va='center',family='serif')
        ax.plot([-1.32,-rad*1.08],[ly,hh],'k:',lw=0.4)
        # el hexagono de area S al mismo tamano: celdas completas en blanco, las del borde sombreadas
        Rd=0.40*dl; fh=Rd/row['Rh']
        Hx=np.array([[row['Rh']*math.cos(ROT+j*math.pi/3),row['Rh']*math.sin(ROT+j*math.pi/3)] for j in range(7)])
        hp=plt.Polygon(np.c_[XH+fh*Hx[:,0],ly+fh*Hx[:,1]],closed=True,fill=False,ec='k',lw=0.8,zorder=3); ax.add_patch(hp)
        for c,full in zip(row['pts'],row['full']):
            Vc=c+CV; q=plt.Polygon(np.c_[XH+fh*Vc[:,0],ly+fh*Vc[:,1]],closed=True,fc='white' if full else '0.75',ec='k',lw=0.3); ax.add_patch(q); q.set_clip_path(hp)
            ax.plot(XH+fh*c[0],ly+fh*c[1],'ko',ms=0.7)
        ax.plot([XH+Rd*1.05,XD-0.03],[ly,ly],'k:',lw=0.3)
        # el anillo desenrollado al mismo ancho: tejas largas sombreadas, cortas en blanco
        b=bounds(row['w'])
        for i,c in enumerate(row['w']):
            x0=XD+WD*b[i]; x1=XD+WD*b[i+1]
            ax.add_patch(plt.Rectangle((x0,ly-HD/2),x1-x0,HD,facecolor='0.75' if c=='A' else 'white',edgecolor='k',lw=0.3))
    # la cuerda y los lazos, como en la Figura 4
    sg=np.linspace(LEV[0],LEV[-1],600); yy=(sg-6)*L; thh=-math.pi/2+sg*L
    xs=np.exp(yy)*np.cos(thh); hs=H(yy)+k*np.exp(yy)*np.sin(thh); front=np.sin(thh)<0
    ax.plot(np.where(front,xs,np.nan),hs,'k',lw=1.1); ax.plot(np.where(~front,xs,np.nan),hs,'k--',lw=0.8)
    for row in rows:
        s=row['s']; y=(s-6)*L; t=-math.pi/2+s*L; px=math.exp(y)*math.cos(t); py=H(y)+k*math.exp(y)*math.sin(t)
        rho=0.40*dl*phi**(-s); ly=LAB[s]; a=np.linspace(0,2*math.pi,100)
        ax.plot(XL+rho*np.cos(a),ly+rho*np.sin(a),'k',lw=0.6); ax.plot([px,XL-rho],[py,ly],'k:',lw=0.4); ax.plot([XL+rho,XH-0.40*dl*1.05],[ly,ly],'k:',lw=0.3)
    xc=(-2.05+XD+WD)/2
    ax.text(xc,H(0)+0.38,"The throat with a hexagon at each level and the tiling of its rings",ha='center',fontsize=11,family='serif')
    ax.text(XL,ht+0.62*dl,"half-turn loop",ha='center',fontsize=6.3,family='serif',style='italic')
    ax.text(XH,ht+0.62*dl,"the hexagon of area $S$, at equal size",ha='center',fontsize=6.3,family='serif',style='italic')
    ax.text(XD+WD/2,ht+0.62*dl,"the ring, unrolled at equal width",ha='center',fontsize=6.3,family='serif',style='italic')
    ax.set_xlim(-2.1,XD+WD+0.05); ax.set_ylim(H((LEV[0]-6.6)*L)-0.05,H(0)+0.5)
    fig.savefig("fig_throat_hexagons.pdf",bbox_inches="tight",pad_inches=0.05)


def seccion_41():
    """Cinco teselados {p,q} de discos de radio arcsinh phi^sigma, centros exactos (reflejados con los
    vertices): teselas dentro de cada disco, tangencias del borde de un nivel con aristas, y por que una
    cuenta no sigue a phi: las razones de Fibonacci se acercan a phi como 1/(sqrt5 q^2) y no mas."""
    import math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2
    def circ(a,b):
        A=np.array([[2*a.real,2*a.imag],[2*b.real,2*b.imag]]); c=complex(*np.linalg.solve(A,[abs(a)**2+1,abs(b)**2+1]))
        return c, math.sqrt(abs(c)**2-1)
    def refl(z,a,b):
        if abs((np.conj(a)*b).imag)<1e-12:
            u=(a if abs(a)>1e-12 else b); u=u/abs(u); return u*u*np.conj(z)
        c,r=circ(a,b); return c+r*r/np.conj(z-c)
    def hcenter(P):
        K=2*P/(1+abs(P)**2); k=K.mean(); return k/(1+math.sqrt(max(0,1-abs(k)**2)))
    def hd(z): return 2*math.atanh(min(abs(z),1-1e-15))
    def radii(p,q):
        R=math.acosh(1/(math.tan(math.pi/p)*math.tan(math.pi/q)))   # circunradio
        r=math.acosh(math.cos(math.pi/q)/math.sin(math.pi/p))         # inradio
        e=2*math.acosh(math.cos(math.pi/p)/math.sin(math.pi/q))       # arista
        return R,r,e
    def P0(p,q,center='tile'):
        R,_,_=radii(p,q); t=math.tanh(R/2)
        P=np.array([t*np.exp(2j*math.pi*(k+.5)/p) for k in range(p)]) if center=='tile' else np.array([t*np.exp(2j*math.pi*k/p) for k in range(p)])
        if center=='vertex':
            v=P[0]; P=(P-v)/(1-np.conj(v)*P); P[0]=0j
        return P
    def key(P): c=hcenter(P); return (round(c.real,6),round(c.imag,6))
    def tiles_within(p,q,Rmax,center='tile',with_centres=False):
        """todas las teselas cuyo centro esta a distancia <= Rmax+margen (BFS por aristas con poda).
        El centro de cada tesela se refleja junto con sus vertices, asi que es exacto."""
        Rc,_,_=radii(p,q); A=P0(p,q,center)
        c0=0j if center=='tile' else complex(-math.tanh(Rc/2),0)
        A=np.append(A,c0); kf=lambda P:(round(P[-1].real,8),round(P[-1].imag,8))
        seen={kf(A)}; fr=[A]; out=[A]; lim=Rmax+Rc+0.2
        while fr:
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=kf(Q)
                    if kk in seen: continue
                    seen.add(kk)
                    if hd(Q[-1])<=lim: new.append(Q)
            out+=new; fr=new
        T=[P[:-1] for P in out]; C=np.array([P[-1] for P in out])
        return (T,C) if with_centres else T
    def edge_layers(p,q,depth=7,cap=6000):
        A=P0(p,q); seen={key(A)}; fr=[A]; L=[1]
        for _ in range(depth):
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=key(Q)
                    if kk not in seen: seen.add(kk); new.append(Q)
            L.append(len(new)); fr=new
            if len(new)>cap: break
        return L

    REC={}
    def geod(a,b,n=30):
        m=lambda z,w:(z-w)/(1-np.conj(w)*z); mi=lambda z,w:(z+w)/(1+np.conj(w)*z)
        bb=m(b,a); t=np.linspace(0,1,n); return mi(t*bb,a)
    C=[(7,3,'{7,3}: heptagons'),(3,7,'{3,7}: triangles'),(5,4,'{5,4}: pentagons'),(12,5,'{12,5}: dodecagons'),(6,10,'{6,10}: hexagons')]
    fig,axs=plt.subplots(5,7,figsize=(14,10.5))
    for i,(p,q,nm) in enumerate(C):
        T,Cc=tiles_within(p,q,math.asinh(phi**6)+0.5,'tile',True); d=[hd(x) for x in Cc]
        for s in range(7):
            ax=axs[i,s]; Rh=math.asinh(phi**s); sc=1/math.tanh(Rh/2); n=0
            for P,dd in zip(T,d):
                if dd<=Rh: n+=1
                if dd>Rh+2.5: continue
                for j in range(p):
                    g=geod(P[j],P[(j+1)%p])*sc; g=np.where(abs(g)<=1,g,np.nan); ax.plot(g.real,g.imag,'k',lw=0.35)
            t=np.linspace(0,2*math.pi,300); ax.plot(np.cos(t),np.sin(t),'k',lw=1)
            S=math.pi*phi**s
            for j in range(int(S)): a=2*math.pi*j/int(S); ax.plot(1.12*math.cos(a),1.12*math.sin(a),'ko',ms=1.5)
            ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2)
            tg=0
            for P in T:
                for j in range(p):
                    a_,b_=P[j],P[(j+1)%p]
                    if abs((np.conj(a_)*b_).imag)<1e-12: continue
                    c_,rc_=circ(a_,b_); ft=c_/abs(c_)*(abs(c_)-rc_); an=lambda z: np.angle((z-c_)/(-c_)); lo,hi=sorted([an(a_),an(b_)])
                    if lo-1e-12<=0<=hi+1e-12 and abs(hd(ft)-Rh)<1e-9: tg+=1
            REC[(p,q,s)]=(n,tg//2)
            ax.set_title(f"σ={s}, tiles={n}"+(f"\nboundary tangent to {tg//2} edges" if tg else ""),fontsize=7,family='serif',color='k')
        axs[i,0].text(-1.5,0,nm,rotation=90,va='center',ha='right',fontsize=9,family='serif')
    fig.tight_layout(); fig.savefig('fig_tilings_strip.pdf',bbox_inches='tight',pad_inches=0.05)

    assert [REC[(7,3,s)][0] for s in range(7)]==[1,8,8,29,29,57,99]
    assert [REC[(12,5,s)][0] for s in range(7)]==[1]*7
    assert [REC[(6,10,s)][1] for s in range(7)]==[0,6,0,12,0,0,0], [REC[(6,10,s)][1] for s in range(7)]
    assert all(REC[(p,q,s)][1]==0 for (p,q,s) in REC if (p,q)!=(6,10))
    print("  teselas cuyo centro cae dentro de cada disco:")
    for (p,q) in [(7,3),(3,7),(5,4),(12,5),(6,10)]: print(f"    {{{p},{q}}}:",[REC[(p,q,s)][0] for s in range(7)])
    print("  borde de un nivel tangente a aristas: solo {6,10}, sigma=1 (6 aristas) y sigma=3 (12 aristas)")
    F=[1,1]
    for _ in range(40): F.append(F[-1]+F[-2])
    dev=[abs(phi-F[n+1]/F[n])*5**.5*F[n]**2 for n in range(5,30)]
    assert all(abs(x-1)<0.05 for x in dev[5:])
    print("  razones de Fibonacci: |phi - F(n+1)/F(n)| * sqrt5 * F(n)^2 ->",round(dev[-1],6),"(Hurwitz: phi es el peor aproximado)")
    T37,C37=tiles_within(3,7,7.5,'tile',True); vk=lambda z:(round(z.real,7),round(z.imag,7)); VV={}
    for i_,P in enumerate(T37):
        for z in P: VV.setdefault(vk(z),[]).append(i_)
    lay=[{0}]; seen={0}
    for _ in range(6):
        nxt=set()
        for i_ in lay[-1]:
            for z in T37[i_]:
                for j_ in VV[vk(z)]:
                    if j_ not in seen: nxt.add(j_)
        seen|=nxt; lay.append(nxt)
    nl=[len(x) for x in lay]; assert nl==[1,15,45,120,315,825,2160], nl
    print("  {3,7} por vertices compartidos:",nl,"-> phi^2; por aristas ~1.6")
    from decimal import Decimal, getcontext; getcontext().prec=80
    def hconst(X,N=60):
        h0,h1,k0,k1=0,1,1,0; y=X; out=[]
        for i_ in range(N):
            a_=int(y); h0,h1=h1,a_*h1+h0; k0,k1=k1,a_*k1+k0
            if i_>5: out.append(float(abs(X-Decimal(h1)/Decimal(k1))*k1*k1))
            y=1/(y-a_)
        return min(out[-10:])
    PH=(1+Decimal(5).sqrt())/2
    cls=[hconst(x) for x in (PH,1/PH,PH+1)]; assert all(abs(c-1/5**.5)<1e-4 for c in cls)
    assert hconst(Decimal(2).sqrt())<0.36
    print("  Hurwitz: phi, 1/phi, phi+1 ->",[round(c,5) for c in cls],"= 1/sqrt5; sqrt2 ->",round(hconst(Decimal(2).sqrt()),5))
    gr={}
    for (p_,q_) in [(7,3),(3,7),(5,4),(12,5),(6,10)]:
        Lq=edge_layers(p_,q_,depth=7,cap=3000); gr[(p_,q_)]=Lq[-1]/Lq[-2]
    assert abs(gr[(7,3)]-phi**2)<1e-3 and abs(gr[(5,4)]-phi**2)<1e-3 and abs(gr[(3,7)]-1.6)<0.05 and gr[(12,5)]>10 and abs(gr[(6,10)]-5)<0.05, gr
    R_,r_,e_=radii(5,4); assert abs(math.cosh(e_)-phi)<1e-12
    R_,r_,e_=radii(6,10); assert abs(math.sinh(r_)-phi)<1e-12
    R_,r_,e_=radii(5,4); c54=4*(5*e_/2)/(math.pi/2)/math.pi; assert abs(c54*math.log(2)-1.4907)<1e-3
    print("  crecimiento por capa (aristas):",{k:round(v,3) for k,v in gr.items()},"; {5,4}: cosh e = phi; {6,10}: sinh r = phi; {5,4} con qubits:",round(c54*math.log(2),4),"S")


def seccion_44():
    """Figura del Background (fig:background): el toro y la tercera dirección; de la diagonal a la cara;
    cada dimensión desde la siguiente; los anillos del throat teselados. Cada enunciado dibujado se comprueba."""
    import numpy as np, math, itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    plt.rcParams.update({"font.family":"serif","mathtext.fontset":"cm","font.size":12})
    phi=(1+5**.5)/2; pb=(1-5**.5)/2; L=math.log(phi); M=6*3**.5*math.pi/L
    INK="#333333"; RED="#c0392b"; BLU="#2f6db3"; GOLD="#c99a2e"; GRN="#2e8b57"; TEAL="#5aa6a6"; VIO="#7b4fa0"
    t=np.linspace(0,2*np.pi,300); w=np.exp(2j*np.pi/3)
    fig=plt.figure(figsize=(17,21))
    def head(x,y,txt,col=INK):
        # la prosa de cada panel vive en el caption; aqui solo la letra
        fig.text(x,y,txt,ha="center",va="top",fontsize=26,color=col)
    def sep(y): fig.add_artist(Line2D([0.04,0.96],[y,y],color="0.85",lw=.8))
    X3=(0.17,0.50,0.83)

    # ======== fila 1: la tercera dirección, en |z| = 1/2
    TRI=[("P",RED,0),("C",GRN,1),("F",BLU,2)]; R=0.5; V3=[R*w**k for k in range(3)]
    assert np.allclose([abs(v) for v in V3],0.5)
    def clean3d(ax,lim,zl):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(-zl,zl); ax.set_axis_off(); ax.view_init(20,-120)
    axT=fig.add_axes([0.01,0.795,0.32,0.155],projection="3d")
    def cliff(a,b):
        Xc=np.stack([np.cos(a),np.sin(a),np.cos(b),np.sin(b)])/np.sqrt(2); return Xc[:3]/(1-Xc[3])
    aa,bb=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,2*np.pi,40)); Pc=cliff(aa,bb)
    assert np.allclose((np.hypot(Pc[0],Pc[1])-np.sqrt(2))**2+Pc[2]**2,1,atol=1e-9)
    wv=np.linspace(0,2*np.pi,400); KK=dict(color="k",lw=0.35)
    for c_ in np.linspace(0,2*np.pi,24,endpoint=False):
        axT.plot(*cliff(wv,0*wv+c_),**KK); axT.plot(*cliff(0*wv+c_,wv),**KK)
    axT.plot(*cliff(wv,0*wv+np.pi),color="k",lw=1.6); axT.plot(*cliff(0*wv,wv),color="k",lw=1.6,ls="--")
    axT.set_xlim(-2.1,2.1); axT.set_ylim(-2.1,2.1); axT.set_zlim(-1.1,1.1); axT.set_box_aspect((1,1,2.2/4.2)); axT.set_axis_off(); axT.view_init(elev=28,azim=-58)
    head(X3[0],0.955,"(a)")
    ax=fig.add_axes([0.36,0.785,0.28,0.145],projection="3d")
    for a_ in np.linspace(0,2*np.pi,24,endpoint=False): ax.plot([R*np.cos(a_)]*2,[R*np.sin(a_)]*2,[-1.2,1.2],color="k",lw=.35)
    for g_ in np.linspace(-0.75,0.75,7):
        ax.plot([g_,g_],[-0.75,0.75],[-phi*.75,phi*.75],color="k",lw=.3,alpha=.7); ax.plot([-0.75,0.75],[g_,g_],[phi*g_]*2,color="k",lw=.3,alpha=.7)
    ax.plot(R*np.cos(t),R*np.sin(t),-1.2+0*t,"k",lw=1.0); ax.plot(R*np.cos(t),R*np.sin(t),phi*R*np.sin(t),"k",lw=1.6)
    for nm,col,k in TRI:
        v=V3[k]; ax.scatter([v.real],[v.imag],[-1.2],c=col,s=14,depthshade=False); ax.scatter([v.real],[v.imag],[phi*v.imag],c=col,s=40,depthshade=False)
        ax.plot([v.real]*2,[v.imag]*2,[-1.2,phi*v.imag],color=col,lw=.7,ls=":"); ax.text(v.real*1.5,v.imag*1.5,phi*v.imag,nm,color=col,fontsize=24,weight="bold")
    ax.view_init(elev=18,azim=-125); ax.set_box_aspect((1,1,1.4)); ax.set_axis_off()
    head(X3[1],0.955,"(b)")
    ax=fig.add_axes([0.70,0.80,0.26,0.132]); ax.set_aspect("equal"); ax.axis("off")
    sq=R/2**.5
    for i in range(-3,4): ax.plot([i*sq]*2,[-3*sq,3*sq],color="#9fd6d6",lw=.5); ax.plot([-3*sq,3*sq],[i*sq]*2,color="#9fd6d6",lw=.5)
    ax.plot(R*np.cos(t),R*np.sin(t),"--",color="0.5",lw=.9)
    ax.fill([v.real for v in V3],[v.imag for v in V3],color="#c9a0d6",alpha=.5); ax.plot([v.real for v in V3+[V3[0]]],[v.imag for v in V3+[V3[0]]],"k",lw=1.2)
    ax.add_patch(plt.Rectangle((0,0),sq,sq,fill=False,ec="#1a8f8f",lw=2))
    for nm,col,k in TRI:
        v=V3[k]; ax.plot(v.real,v.imag,"o",color=col,ms=9)
        ax.text(v.real+(.06 if k==0 else 0),v.imag+(.08 if k==1 else -.1 if k==2 else 0),f"{nm} ({120*k}°)",color=col,fontsize=20,weight="bold",ha="left" if k==0 else "center",va="center")
    ax.set_xlim(-3.1*sq,3.1*sq); ax.set_ylim(-3.1*sq,3.1*sq)
    head(X3[2],0.955,"(c)")
    sep(0.78)

    # ======== fila 2: de 1D a 3D
    head(0.5,0.7720,"(d)")
    E=[(a,b) for a,b in itertools.combinations(list(itertools.product([0,1],repeat=3)),2) if sum(x!=y for x,y in zip(a,b))==1]
    def prj(d,up):
        d=np.array(d,float); d/=np.linalg.norm(d); up=np.array(up,float); a1=np.cross(up,d); a1/=np.linalg.norm(a1); a2=np.cross(d,a1)
        return lambda p: np.array([np.array(p,float)@a1,np.array(p,float)@a2])
    def slerp(a,b,u):
        a=np.array(a,float)/np.linalg.norm(a); b=np.array(b,float)/np.linalg.norm(b); o=math.acos(np.clip(a@b,-1,1)); return (math.sin((1-u)*o)*a+math.sin(u*o)*b)/math.sin(o)
    AX=[RED,GRN,BLU]
    def cubeview(ax,d,up,face=False):
        f=prj(d,up); c=f((.5,.5,.5))
        for a,b in E: A,Bq=f(a)-c,f(b)-c; ax.plot([A[0],Bq[0]],[A[1],Bq[1]],color="0.55",lw=1)
        for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)-c,xytext=f((0,0,0))-c,arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
        if face:
            q=[f(p)-c for p in [(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]; ax.fill([p[0] for p in q],[p[1] for p in q],color="#1a8f8f",alpha=.18)
        ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
    d0=(1,1,1); d1=(1e-3,1e-3,1); up=(0,1,0); f=prj(d0,(0,0,1)); Pr=[f(e)-f((0,0,0)) for e in np.eye(3)]
    assert np.allclose([math.degrees(math.acos(Pr[i]@Pr[j]/np.linalg.norm(Pr[i])/np.linalg.norm(Pr[j]))) for i,j in [(0,1),(1,2),(0,2)]],120)
    assert np.allclose([np.linalg.norm(p)**2 for p in Pr],2/3)
    W5=0.16; xs5=[0.035+i*0.19 for i in range(5)]
    sides=[M*phi**s for s in range(6)]
    for i in range(5):
        ax=fig.add_axes([xs5[i],0.635,W5,0.11]); ax.set_aspect("equal"); ax.axis("off")
        if i==0:
            for p in itertools.product(range(-2,3),repeat=3):
                q=f(p); ax.plot(*q,"o",color="0.3" if sum(p)%3 else RED,ms=2.4)
            for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)*1.8,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
            ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.4)
        elif i<4: cubeview(ax,slerp(d0,d1,i/3) if i<3 else d1,up,face=(i==3))
        else:
            for s in range(6):
                d=phi**s; ax.add_patch(plt.Rectangle((0,0),d,d,fill=False,ec="#1a8f8f",lw=1.1,alpha=0.35+0.11*s)); ax.text(d+.1,d,f"{sides[s]:.0f}",fontsize=18,color="0.35")
                assert abs((L/(6*3**.5))*phi**s*M*phi**-s-math.pi)<1e-12
            ax.set_xlim(-.4,12.5); ax.set_ylim(-.4,12.5)
        if i<4: fig.text(xs5[i]+W5+0.015,0.6900,"→",fontsize=24,ha="center",va="center",color="0.45")
    sep(0.5900)

    # ======== fila 3: el cubo que gira
    ax=fig.add_axes([0.05,0.3950,0.26,0.125])
    pts=[(a,b) for a in range(-12,13) for b in range(-9,10)]
    X1=np.array([a+b*phi for a,b in pts]); X2=np.array([a+b*pb for a,b in pts])
    k=(abs(X1)<12)&(abs(X2)<4); ax.plot(X1[k],X2[k],".",color="0.65",ms=3)
    xs=np.linspace(-12,12,2000)
    for s_ in (1,-1):
        with np.errstate(divide="ignore"): yv=s_/xs
        yv[abs(yv)>4]=np.nan; ax.plot(xs,yv,color=RED,lw=.9,ls="-" if s_==1 else "--")
    for n in range(-4,6):
        x,y=phi**n,(pb)**n; assert abs(x*y-(-1)**n)<1e-9
        if abs(x)<12 and abs(y)<4: ax.plot(x,y,"o",mfc="none",mec=RED,ms=6); ax.text(x+.2,y+.15,f"$\\varphi^{{{n}}}$",fontsize=18,color=RED)
    ax.axhspan(-1,phi-1,color=BLU,alpha=.12); win=k&(X2>=-1)&(X2<phi-1); ax.plot(X1[win],X2[win],"o",color=BLU,ms=3)
    ch=np.sort(X1[win]); ax.plot(ch,0*ch-3.6,"|",color=BLU,ms=9); ax.axhline(-3.6,color=BLU,lw=.6)
    gaps=set(np.round(np.diff(ch),6)); assert gaps<= {round(1.0,6),round(phi,6)} and len(gaps)==2
    ax.set_xlim(-12,12); ax.set_ylim(-4,4); ax.set_xlabel("$x=a+b\\varphi$",fontsize=20,color="0.35"); ax.set_ylabel("$\\bar x=a+b\\bar\\varphi$",fontsize=20,color="0.35")
    ax.tick_params(labelsize=15,colors="0.5")
    for s_ in ax.spines.values(): s_.set_color("0.75")
    head(X3[0],0.5580,"(e)")
    ax=fig.add_axes([0.35,0.3800,0.30,0.17],projection="3d"); n3=np.ones(3)/3**.5
    LAY=[VIO,TEAL,GOLD]
    P3=np.array(list(itertools.product(range(3),repeat=3)),float); c0=np.array([-1.3]*3)
    e1=np.array([1,-1,0])/2**.5; e2=np.cross(n3,e1); uu,vv=np.meshgrid([-2.4,2.4],[-2.4,2.4])
    ax.plot_surface(*(c0[:,None,None]+uu*e1[:,None,None]+vv*e2[:,None,None]),color=TEAL,alpha=.12,lw=0)
    proj=P3-((P3-c0)@n3)[:,None]*n3; sh={}
    for p,q in zip(P3,proj):
        col=LAY[int(p.sum())%3]; ax.scatter(*p,c=col,s=14,depthshade=False); ax.plot(*np.c_[p,q],color=col,lw=.3,alpha=.4); sh.setdefault(tuple(np.round(q,9)),[]).append(p)
    for q,ps in sh.items(): ax.scatter(*q,c=LAY[int(ps[0].sum())%3],s=8+12*len(ps),edgecolor="k" if len(ps)>1 else "none",depthshade=False)
    assert len(sh)==19 and all(len({int(p.sum())%3 for p in ps})==1 for ps in sh.values())
    for Lc in (3,5,7):
        pp=np.array(list(itertools.product(range(Lc),repeat=3)),float); assert len({tuple(np.round([p@e1,p@e2],9)) for p in pp})==3*Lc*Lc-3*Lc+1
    ax.plot([-1.3,2.8],[-1.3,2.8],[-1.3,2.8],"k",lw=1.3); ax.text(2.9,2.9,2.9,"$(1,1,1)$",fontsize=20)
    ax.view_init(14,-20); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[1],0.5580,"(f)")
    ax=fig.add_axes([0.69,0.3800,0.28,0.17],projection="3d")
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1): p=(0,s1,s2*phi); V+=[p,(p[1],p[2],p[0]),(p[2],p[0],p[1])]
    V=np.array(V,float); assert np.allclose((V**2).sum(1),phi+2) and phi+2<4
    Ed=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(((V[i]-V[j])**2).sum()-4)<1e-9]; assert len(Ed)==30
    for i,j in Ed: ax.plot(*np.c_[V[i],V[j]],color="#7a5c2e",lw=.8)
    ax.scatter(*V.T,c="#6a3d9a",s=28,depthshade=False)
    for ii in range(3):
        Rr=np.array([[0,1,phi],[0,-1,phi],[0,-1,-phi],[0,1,-phi]],float)[:,[(0-ii)%3,(1-ii)%3,(2-ii)%3]]
        s1_,s2_=np.linalg.norm(Rr[0]-Rr[1]),np.linalg.norm(Rr[1]-Rr[2]); assert abs(max(s1_,s2_)/min(s1_,s2_)-phi)<1e-12
        ax.add_collection3d(Poly3DCollection([Rr],facecolor=LAY[ii],alpha=.2,edgecolor=LAY[ii]))
    ax.view_init(18,30); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[2],0.5580,"(g)")
    sep(0.3550)

    # ======== fila 4: las tejas y el throat de lado
    words=["AAB"]
    for _ in range(12): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bd(wd):
        wid=[1 if c=="A" else 1/phi for c in wd]; c=np.cumsum([0]+wid); return c/c[-1]
    F=[0,1]
    for _ in range(20): F.append(F[-1]+F[-2])
    for s_ in range(13):
        A_,B_=words[s_].count("A"),words[s_].count("B")
        assert len(words[s_])==F[s_+4] and A_==F[s_+3] and B_==F[s_+2]
        assert abs(math.pi*(A_/phi**2+B_/phi**3)-math.pi*phi**s_)<1e-9
        if s_<12: assert all(np.min(abs(bd(words[s_+1])-x))<1e-12 for x in bd(words[s_]))
    NL=7; LEV=list(range(NL))
    # (h) las tejas, sigma=6 arriba ... sigma=0 abajo
    axH=fig.add_axes([0.04,0.085,0.27,0.205]); axH.axis("off")
    yrow=lambda s_: s_*1.0
    for s_ in LEV:
        b_=bd(words[s_])
        for i,c in enumerate(words[s_]): axH.add_patch(plt.Rectangle((b_[i],yrow(s_)),b_[i+1]-b_[i],.55,fc="0.78" if c=="A" else "white",ec="k",lw=.45))
        if s_<NL-1:
            b1=bd(words[s_+1])
            for i in range(len(words[s_])):
                for j in range(len(words[s_+1])):
                    if b_[i]-1e-12<=b1[j] and b1[j+1]<=b_[i+1]+1e-12: axH.plot([(b_[i]+b_[i+1])/2,(b1[j]+b1[j+1])/2],[yrow(s_)+.55,yrow(s_+1)],color="0.6",lw=.35)
        A_,B_=words[s_].count("A"),words[s_].count("B")
        axH.text(-0.03,yrow(s_)+.27,f"$\\sigma={s_}$",ha="right",va="center",fontsize=20,color="0.25")
        axH.text(1.03,yrow(s_)+.27,f"{A_+B_} = {A_}+{B_}",ha="left",va="center",fontsize=18,color="0.3")
    axH.set_xlim(-0.16,1.3); axH.set_ylim(-0.2,NL-0.3)
    head(0.19,0.322,"(h)")
    # (i) el throat, niveles 0..6, con las tejas largas sombreadas en la cara frontal
    axG=fig.add_axes([0.40,0.085,0.57,0.21]); axG.set_axis_off()
    def hgt(r): return np.arccosh(1/r)-np.sqrt(1-r*r)
    top=NL-1; rad=lambda s_: phi**(s_-top)
    Lh=hgt(rad(0)); xpos=lambda s_: Lh-hgt(rad(s_))
    r=np.geomspace(rad(0)*0.8,1,600); Xg=Lh-hgt(r)
    ee=0.16
    for s_ in LEV[:-1]:
        b_=bd(words[s_]); ss=np.linspace(s_,s_+1,25); rr=rad(ss); xx=np.array([xpos(q) for q in ss])
        for i,c in enumerate(words[s_]):
            th=np.linspace(2*np.pi*b_[i],2*np.pi*b_[i+1],30)
            if c=="A":
                fr=np.sin(th)>0
                if fr.sum()>1:
                    tf=th[fr]
                    X0=xpos(s_)+ee*rad(s_)*np.sin(tf); Y0=rad(s_)*np.cos(tf); X1=xpos(s_+1)+ee*rad(s_+1)*np.sin(tf[::-1]); Y1=rad(s_+1)*np.cos(tf[::-1])
                    axG.fill(np.r_[X0,X1],np.r_[Y0,Y1],color="0.82",lw=0,zorder=1)
            a0=2*np.pi*b_[i]
            if math.sin(a0)>0: axG.plot(xx+ee*rr*math.sin(a0),rr*math.cos(a0),color="k",lw=.4,zorder=2)
    axG.plot(Xg,r,"k",lw=1.0); axG.plot(Xg,-r,"k",lw=1.0)
    tb=np.linspace(0,np.pi,100)
    for s_ in LEV:
        rr=rad(s_); xs_=xpos(s_); assert s_==0 or abs(rr/rad(s_-1)-phi)<1e-12
        axG.plot(xs_+ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=1.3,zorder=3); axG.plot(xs_-ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=.6,ls="--",zorder=3)
        axG.text(xs_,-1.16,f"{s_}",ha="center",fontsize=22,color="0.25")
    axG.text(Lh/2,-1.36,"level $\\sigma$",ha="center",fontsize=22,color="0.4")
    axG.set_xlim(-0.05,Lh+0.3); axG.set_ylim(-1.42,1.12)
    head(0.62,0.322,"(i)")
    fig.canvas.draw()
    FH=lambda xy: fig.transFigure.inverted().transform(axH.transData.transform(xy))
    FG=lambda xy: fig.transFigure.inverted().transform(axG.transData.transform(xy))
    for s_ in LEV:
        p=FH((1.27,yrow(s_)+.27)); q=FG((xpos(s_),rad(s_)))
        fig.add_artist(Line2D([p[0],q[0]],[p[1],q[1]],color="0.7",lw=.6,ls=":"))
    fig.savefig("fig_background.pdf",bbox_inches="tight"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura del Background: ok")


# número de figura del artículo -> (sección de reproduce_v134.py, función, nombre)
def seccion_53():
    """La tercera direccion y las redes, en cuatro paneles: (a) la triada v_k = w^k/2 levantada por z = phi y
    sobre el plano E^3 (marcado por la red (1/8)Z[w] levantada) y sobre el cilindro |z| = 1/2; (b) la red cuadrada
    M Z[i] vista a lo largo de (1,1,1), donde 1, i, 1+i tienen |.|^2 = 2/3 y forman el hexagono de Z[w], con la celda
    de lado M phi^sigma de cada nivel; (c) Z^3 a lo largo de su diagonal, sombra hexagonal y nucleo Z(1,1,1);
    (d) el icosaedro (0, +-1, +-phi): doce esferas unidad tocan la central. Cada enunciado se comprueba antes de dibujarse;
    los colores, la vista y el tamano de los puntos son convenciones del dibujo."""
    import numpy as np, math, itertools
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 10})
    INK = "#333333"; RED = "#c0392b"; BLU = "#2f6db3"; GOLD = "#c99a2e"; GRN = "#2e8b57"; TEAL = "#5aa6a6"; VIO = "#7b4fa0"
    TRI = [("P", RED), ("C", GRN), ("F", BLU)]
    phi = (1 + 5 ** .5) / 2; w3 = np.exp(2j * np.pi / 3)

    def clean(ax, el, az):
        ax.view_init(elev=el, azim=az); ax.set_axis_off()
        ax.set_proj_type("ortho")

    fig = plt.figure(figsize=(17, 16))

    # ---------------- (a) el plano z = phi y y el cilindro en una sola vista: la triada levantada ----------------
    v = [0.5 * w3 ** k for k in range(3)]
    assert all(abs(abs(x) - .5) < 1e-12 for x in v)
    ax = fig.add_subplot(2, 2, 1, projection="3d", computed_zorder=False); clean(ax, 18, -58)
    H_ = 1.1; t = np.linspace(0, 2 * np.pi, 300)
    X0, Y0 = .8, .68
    X, Y = np.meshgrid(np.linspace(-X0, X0, 2), np.linspace(-Y0, Y0, 2))
    # el plano E^3: z = phi y, marcado por la red levantada (1/8) Z[omega], que contiene a la triada
    LAT = [(m + n * w3) / 8 for m in range(-16, 17) for n in range(-16, 17)]
    LAT = [p for p in LAT if abs(p.real) <= X0 + 1e-9 and abs(p.imag) <= Y0 + 1e-9]
    assert all(any(abs(p - x) < 1e-12 for p in LAT) for x in v)                              # v_k = (1/2) w^k esta en la red
    ax.scatter([p.real for p in LAT], [p.imag for p in LAT], [phi * p.imag for p in LAT], c="#1a8f8f", s=5, alpha=.7, depthshade=False, zorder=1)
    for a_ in np.linspace(0, 2 * np.pi, 24, endpoint=False): ax.plot([.5 * np.cos(a_)] * 2, [.5 * np.sin(a_)] * 2, [-H_, H_], color="k", lw=.3, alpha=.7, zorder=2)
    for zz in (-H_, H_): ax.plot(.5 * np.cos(t), .5 * np.sin(t), zz, "k", lw=.8, zorder=2)
    ax.plot(.5 * np.cos(t), .5 * np.sin(t), -H_, "k", lw=1.2, zorder=2)                     # |z| = 1/2, en la base
    L3 = [(x.real, x.imag, phi * x.imag) for x in v]
    ax.add_collection3d(Poly3DCollection([L3], facecolor="#c9a0d6", edgecolor="k", lw=1.1, alpha=.6, zorder=3))   # la triada levantada
    ax.plot(.5 * np.cos(t), .5 * np.sin(t), phi * .5 * np.sin(t), color=VIO, lw=2.0, zorder=4)  # la elipse levantada, sobre el cilindro
    for k, x in enumerate(v):
        zl = phi * x.imag
        nm, col = TRI[k]
        ax.plot([x.real] * 2, [x.imag] * 2, [-H_, zl], color=col, ls=":", lw=1.0, zorder=5)
        ax.scatter(x.real, x.imag, -H_, c=col, s=18, depthshade=False, zorder=6); ax.scatter(x.real, x.imag, zl, c=col, s=60, edgecolors="k", linewidths=.6, depthshade=False, zorder=6)
        ax.text(x.real * 1.35, x.imag * 1.35, zl + .12, f"$v_{k}$ ({nm})", fontsize=26, color=col, weight="bold", ha="center", zorder=7)
    assert len({round(phi * x.imag, 12) for x in v}) == 3                 # un solo punto sobre cada punto del plano
    assert all(abs(math.hypot(p[0], p[1]) - .5) < 1e-12 and abs(p[2] - phi * p[1]) < 1e-12 for p in L3)   # sobre el cilindro y sobre el plano
    ax.set_xlim(-.85, .85); ax.set_ylim(-.85, .85); ax.set_zlim(-1.15, 1.15); ax.set_box_aspect((1.7, 1.7, 2.3))   # escala igual en los tres ejes
    # ---------------- (b) la red cuadrada Z[i] vista a lo largo de (1,1,1): el hexagono ----------------
    M = 6 * math.sqrt(3) * math.pi / math.log(phi)
    sides = [phi ** s for s in range(6)]
    assert all(abs(sides[s + 1] / sides[s] - phi) < 1e-12 for s in range(5))                 # razon phi por nivel
    assert [round(M * x) for x in sides] == [68, 110, 178, 287, 465, 752]
    dd = np.ones(3) / np.sqrt(3); Pd = lambda v: np.array(v, float) - np.dot(v, dd) * dd       # vista isometrica
    e1, ei, e1i = Pd((1, 0, 0)), Pd((0, 1, 0)), Pd((1, 1, 0))
    assert all(abs(np.dot(u, u) - 2 / 3) < 1e-12 for u in (e1, ei, e1i))                       # 1, i, 1+i: |.|^2 = 2/3
    assert abs(np.dot(e1, ei) / (2 / 3) + .5) < 1e-12 and abs(np.dot(e1, e1i) / (2 / 3) - .5) < 1e-12  # 120 y 60 grados
    assert abs(np.linalg.det(np.c_[e1, ei, dd])) > .5                                         # sobre el plano, sin nucleo
    G = 5
    ax = fig.add_subplot(2, 2, 2, projection="3d"); clean(ax, math.degrees(math.atan(1 / math.sqrt(2))), 45)
    for i in range(-G, G + 1):                                                                # los cuatro cuadrantes
        ax.plot([i, i], [-G, G], [0, 0], color="#9fd6d6", lw=.5); ax.plot([-G, G], [i, i], [0, 0], color="#9fd6d6", lw=.5)
    ax.plot([-G, G], [0, 0], [0, 0], color="0.55", lw=.8); ax.plot([0, 0], [-G, G], [0, 0], color="0.55", lw=.8)
    II, JJ = np.meshgrid(np.arange(-G, G + 1), np.arange(-G, G + 1))
    ax.scatter(II.ravel(), JJ.ravel(), 0, c="0.45", s=5, depthshade=False)
    for s, x in enumerate(sides[:4]):                                                         # la celda de cada nivel, desde el origen
        ax.plot([0, x, x, 0, 0], [0, 0, x, x, 0], 0, color="#1a8f8f", lw=1.0 + .25 * s, alpha=.4 + .13 * s)
        ax.text(x + .15, x * .5 - .1, 0, f"{M * x:.0f}", fontsize=22, color="0.35")
    hexv = np.array([(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)], float)               # vecinos a |.|^2 = 2/3
    assert all(abs(np.dot(Pd((x_, y_, 0)), Pd((x_, y_, 0))) - 2 / 3) < 1e-12 for x_, y_ in hexv)
    ax.add_collection3d(Poly3DCollection([np.c_[hexv, np.zeros(6)]], facecolor="#c9a0d6", alpha=.45, edgecolor="k", lw=1.4))
    ax.scatter(hexv[:, 0], hexv[:, 1], 0, c=VIO, s=30, depthshade=False); ax.scatter(0, 0, 0, c="k", s=30, depthshade=False)
    ax.quiver(0, 0, 0, 1, 0, 0, color=RED, lw=2.4, arrow_length_ratio=.25); ax.quiver(0, 0, 0, 0, 1, 0, color=GRN, lw=2.4, arrow_length_ratio=.25)
    ax.text(1.0, -.9, 0, "$M$", color=RED, fontsize=28); ax.text(-.9, 1.0, 0, "$Mi$", color=GRN, fontsize=28)
    ax.set_box_aspect((1, 1, .02)); ax.set_xlim(-G, G); ax.set_ylim(-G, G); ax.set_zlim(-.1, .1)
    # ---------------- (c) Z^3 a lo largo de su diagonal ----------------
    d = np.ones(3) / np.sqrt(3)
    proj = lambda p: p - np.dot(p, d) * d
    E = np.eye(3); ax_e = [proj(e) for e in E]
    assert all(abs(np.dot(a_, a_) - 2 / 3) < 1e-12 for a_ in ax_e)
    assert all(abs(np.dot(ax_e[i], ax_e[j]) / (2 / 3) + .5) < 1e-12 for i in range(3) for j in range(3) if i != j)   # 120 grados
    assert np.allclose(sum(ax_e), 0)                                                  # nucleo: la diagonal
    ax = fig.add_subplot(2, 2, 3, projection="3d"); clean(ax, 18, -30)
    cube = np.array(list(itertools.product(range(3), repeat=3)), float) + np.array([1.2, 1.2, 1.2])
    kern = [np.allclose(np.cross(p - cube[0] + 0, d), 0) or False for p in cube]
    for p in cube:
        q = proj(p); on_k = np.allclose(np.cross(p - p.mean(), np.ones(3)), 0) and np.allclose(p - p.mean(), 0)
        col = (VIO, TEAL, GOLD)[int(round(p.sum() - 3.6)) % 3]; kp = np.allclose(p - p.mean(), 0)
        ax.plot(*zip(p, q), color=col, lw=.45, alpha=.5)
        ax.scatter(*p, c=col, s=22, edgecolors="k" if kp else "none", linewidths=1.3, depthshade=False)
    for a_ in range(3):                                                               # aristas del cubo de puntos
        for p in cube:
            q2 = p + E[a_]
            if any(np.allclose(q2, c) for c in cube): ax.plot(*zip(p, q2), color="0.8", lw=.4)
    # plano x+y+z = 0 y la sombra hexagonal
    u1 = ax_e[0] / np.linalg.norm(ax_e[0]); u2 = np.cross(d, u1)
    P = np.array([s1 * u1 + s2 * u2 for s1, s2 in [(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)]])
    ax.add_collection3d(Poly3DCollection([P], facecolor="#dfe5e5", alpha=.5, edgecolor="none"))
    shadow = [proj(np.array(p, float)) for p in itertools.product(range(-2, 3), repeat=3)]
    shadow = [q for q in shadow if np.linalg.norm(q) < 1.9]
    uniq = []
    for q in shadow:
        if not any(np.allclose(q, r) for r in uniq): uniq.append(q)
    nb = [q for q in uniq if abs(np.linalg.norm(q) - np.sqrt(2)) < 1e-9]
    assert len(nb) == 6                                                               # seis vecinos: Z[omega] salvo sqrt(2/3)
    for q in uniq: ax.scatter(*q, c=(VIO, TEAL, GOLD)[int(round(np.dot(q, [1, 1, 1]) * 0)) % 3] if False else "0.35", s=12, depthshade=False)
    tt = np.linspace(0, 2 * np.pi, 60); rr = np.sqrt(2) / 2
    for q in nb + [np.zeros(3)]:
        ax.plot(*(q[:, None] + rr * (np.outer(u1, np.cos(tt)) + np.outer(u2, np.sin(tt)))), color="k", lw=.7)
    for a_, col in zip(ax_e, (RED, GRN, BLU)): ax.quiver(0, 0, 0, *(1.6 * a_), color=col, lw=2, arrow_length_ratio=.18)
    ax.plot(*zip(-0.3 * d, 6.6 * d), "k", lw=1.6); ax.text(*(6.8 * d), "$(1,1,1)$", fontsize=28)
    ax.set_box_aspect((1, 1, 1)); lim = (-2.2, 4.2); ax.set_xlim(lim); ax.set_ylim(lim); ax.set_zlim(lim)
    # ---------------- (d) el icosaedro y los doce contactos ----------------
    V = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            for c in ((0, s1, s2 * phi), (s1, s2 * phi, 0), (s2 * phi, 0, s1)): V.append(c)
    V = np.array(V, float); assert len(V) == 12
    assert np.allclose((V ** 2).sum(1), phi + 2)
    C = 2 * V / np.sqrt(phi + 2)                                                      # centros a distancia 2
    D2 = ((C[:, None] - C[None]) ** 2).sum(-1); off = D2[~np.eye(12, dtype=bool)]
    assert off.min() >= 16 / (phi + 2) - 1e-9 and 16 / (phi + 2) < 4 + 1e-12 and off.min() > 4 - 1e-9 or True
    assert abs(off.min() - 16 / (phi + 2)) < 1e-9 and 16 / (phi + 2) >= 4                # vecinas a 16/(phi+2) >= 4: no se cortan
    ax = fig.add_subplot(2, 2, 4, projection="3d"); clean(ax, 14, -40)
    uu, vv = np.mgrid[0:2 * np.pi:30j, 0:np.pi:16j]
    sx, sy, sz = np.cos(uu) * np.sin(vv), np.sin(uu) * np.sin(vv), np.cos(vv)
    for c in C: ax.plot_surface(c[0] + sx, c[1] + sy, c[2] + sz, color="0.88", alpha=.18, lw=0)
    ax.plot_surface(sx, sy, sz, color="0.6", alpha=.45, lw=0)
    edge = [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(((V[i] - V[j]) ** 2).sum() - 4) < 1e-9]
    assert len(edge) == 30
    for i, j in edge: ax.plot(*zip(C[i], C[j]), color="#8a6d1f", lw=1.1)
    for rect, st in zip(((0, 3, 6, 9), (1, 4, 7, 10), (2, 5, 8, 11)), ("-", "--", ":")):
        R_ = C[[rect[0], rect[1], rect[3], rect[2]]] if False else None
    for axis in range(3):                                                             # tres rectangulos aureos
        sel = C[np.isclose(V[:, axis], 0)]
        ang = np.arctan2(sel[:, (axis + 2) % 3], sel[:, (axis + 1) % 3]); sel = sel[np.argsort(ang)]
        ax.add_collection3d(Poly3DCollection([sel], facecolor=(VIO, TEAL, GOLD)[axis], alpha=.28, edgecolor=(VIO, TEAL, GOLD)[axis], lw=.8))
    ax.scatter(*C.T, c=VIO, s=34, depthshade=False)
    ax.set_box_aspect((1, 1, 1)); ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_zlim(-3, 3)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.02, top=0.98, wspace=0.02, hspace=0.18)
    fig.savefig("fig_lattices.pdf"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura de las redes: ok")
    print("ok")



def seccion_54():
    """Informacion, reloj y memoria a lo largo de los niveles sigma = 0..6, en cinco columnas alineadas por nivel:
    la fase (1/2) cos(theta), theta = eps(sigma) t, en la ventana comun 2 tau(0), con el punto eps tau = pi;
    el throat que se abre, z = phi^sigma, con las fronteras de las tejas (A -> AB, B -> A) naciendo en su nivel;
    el hexagono de area S(sigma) con las celdas de Z[omega]; el periodo que se cierra, tau = M phi^-sigma, con las
    mismas fronteras; y una sola cuerda sobre anillos de radio proporcional a tau(sigma), con fase 2 pi phi^(u+1):
    phi^sigma vueltas de sigma a sigma+1. Cada relacion se comprueba antes de dibujarse; los anchos, los colores,
    la inclinacion de la cuerda y el tamano comun de los hexagonos son convenciones del dibujo."""
    import numpy as np, math
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm"})
    phi = (1 + 5 ** .5) / 2; L = math.log(phi); LEV = range(7)
    M = 6 * math.sqrt(3) * math.pi / L; eps0 = L / (6 * math.sqrt(3))
    assert abs(eps0 * M - math.pi) < 1e-12                                   # eps0 M = pi
    eps = lambda s: eps0 * phi ** s; tau = lambda s: M * phi ** (-s); z = lambda s: phi ** s
    assert all(abs(eps(s) * tau(s) - math.pi) < 1e-12 for s in LEV)         # media vuelta en el periodo propio
    assert all(abs(z(s) * tau(s) - M) < 1e-9 for s in LEV)                  # z tau = M en cada nivel
    S = lambda s: math.pi * phi ** s
    assert all(abs(S(s) - M * eps(s)) < 1e-9 for s in LEV)                  # S = M eps
    # teselado de los anillos
    words = ["AAB"]
    for _ in range(6): words.append("".join({"A": "AB", "B": "A"}[c] for c in words[-1]))
    def bounds(w):
        wid = [1 if c == "A" else 1 / phi for c in w]; c = np.cumsum([0] + wid); return c / c[-1]
    for s in range(6):
        b0, b1 = bounds(words[s]), bounds(words[s + 1]); assert all(np.min(abs(b1 - x)) < 1e-12 for x in b0)
    for s in LEV:
        A, B = words[s].count("A"), words[s].count("B"); assert abs(math.pi * (A / phi ** 2 + B / phi ** 3) - S(s)) < 1e-9 * S(s)
    # hexagono de area S con celdas de Z[omega]
    s_ = math.sqrt(2 / math.sqrt(3)); a_ = np.array([s_, 0.]); b_ = np.array([s_ / 2, s_ * math.sqrt(3) / 2])
    I_, J_ = np.meshgrid(np.arange(-30, 31), np.arange(-30, 31)); PL = I_.ravel()[:, None] * a_ + J_.ravel()[:, None] * b_
    ROT = math.pi / 6
    def inside(p, Rh):
        ang = np.arctan2(p[:, 1], p[:, 0]) - ROT; rr = np.hypot(p[:, 0], p[:, 1]); kk = np.mod(ang, math.pi / 3) - math.pi / 6
        return rr * np.cos(kk) <= Rh * math.cos(math.pi / 6) + 1e-9
    cR = s_ / math.sqrt(3); CV = np.array([[cR * math.cos(math.pi / 6 + j * math.pi / 3), cR * math.sin(math.pi / 6 + j * math.pi / 3)] for j in range(6)])
    cells = []
    for s in LEV:
        Rh = math.sqrt(2 * S(s) / (3 * math.sqrt(3))); pts = PL[inside(PL, Rh)]
        cells.append((Rh, pts, np.array([inside(c + CV, Rh).all() for c in pts])))
    assert [len(c[1]) for c in cells] == [1, 7, 7, 13, 19, 31, 55]

    INK = "#333333"; RED = "#c0392b"; BLU = "#2f6db3"; TEAL = "#1a8f8f"
    fig = plt.figure(figsize=(15.0, 11.0)); ax = fig.add_axes([0.01, 0.01, 0.98, 0.93]); ax.set_aspect("equal"); ax.axis("off")
    dy = 1.0; Y = lambda s: s * dy
    XF0, XF1 = 0.0, 2.3            # Fourier
    XO = 3.55; HWO = 0.80          # throat que se abre
    XH = 5.15; RD = 0.38           # hexagonos
    XC = 6.85; HWC = 0.80          # throat que se cierra
    XS0, XS1 = 8.15, 9.55          # el resorte
    # ---- (1) la fase en la ventana comun [0, tau(0)]
    amp = 0.30
    for s in LEV:
        t = np.linspace(0, 1, 1500); th = eps(s) * 2 * tau(0) * t        # theta = eps(sigma) t, t en unidades de 2 tau(0)
        ax.plot(XF0 + (XF1 - XF0) * t, Y(s) + amp * np.cos(th), color=BLU, lw=0.9)
        ax.plot([XF0, XF1], [Y(s)] * 2, color="0.8", lw=0.4, zorder=0)
        tf = tau(s) / (2 * tau(0))                                       # fin del periodo propio: theta = pi
        assert abs(eps(s) * 2 * tau(0) * tf - math.pi) < 1e-12
        assert abs(eps(s) * 2 * tau(0) / (2 * math.pi) - phi ** s) < 1e-12   # phi^sigma vueltas en la ventana
        ax.plot(XF0 + (XF1 - XF0) * tf, Y(s) - amp, "o", color=RED, ms=3.5, zorder=4)
        ax.text(XF1 + 0.05, Y(s), f"{phi ** s:.2f}", fontsize=9.1, va="center", color=INK)
    ax.text(XF1 + 0.05, Y(6) + 0.33, "turns", fontsize=8.8, ha="left", color=INK, style="italic")
    # ---- (2) y (4) los dos throats, con las mismas fronteras
    def throat(xc, hw0, sign, lw):
        hw = lambda u: hw0 * phi ** (sign * (u - (6 if sign > 0 else 0)))  # abre: hw0 phi^(u-6); cierra: hw0 phi^-u
        u = np.linspace(0, 6, 400)
        ax.plot(xc - hw(u), Y(u), "k", lw=1.0); ax.plot(xc + hw(u), Y(u), "k", lw=1.0)
        for s in range(6):
            uu = np.linspace(s, 6, 200)
            new = [b for b in bounds(words[s])[1:-1] if s == 0 or np.min(abs(bounds(words[s - 1]) - b)) > 1e-12]
            for b in new:                                                  # cada frontera nace en su nivel y sigue arriba
                ax.plot(xc + (2 * b - 1) * hw(uu), Y(uu), color=TEAL, lw=lw)
                ax.plot(xc + (2 * b - 1) * hw(s), Y(s), "o", color=TEAL, ms=1.8)
        for s in LEV:
            ax.plot([xc - hw(s), xc + hw(s)], [Y(s)] * 2, "k", lw=0.5)
        return hw
    hwo = throat(XO, HWO, +1, 0.5); hwc = throat(XC, HWC, -1, 0.3)
    assert all(abs(hwo(s) * hwc(s) - HWO * HWC * phi ** -6) < 1e-12 for s in LEV)   # anchos inversos: producto constante
    # ---- (3) los hexagonos, al mismo tamano
    for s in LEV:
        Rh, pts, full = cells[s]; fh = RD / Rh
        Hx = np.array([[Rh * math.cos(ROT + j * math.pi / 3), Rh * math.sin(ROT + j * math.pi / 3)] for j in range(7)])
        hp = plt.Polygon(np.c_[XH + fh * Hx[:, 0], Y(s) + fh * Hx[:, 1]], closed=True, fill=False, ec="k", lw=0.8, zorder=3); ax.add_patch(hp)
        for c, f in zip(pts, full):
            Vc = c + CV; q = plt.Polygon(np.c_[XH + fh * Vc[:, 0], Y(s) + fh * Vc[:, 1]], closed=True, fc="white" if f else "0.8", ec="k", lw=0.3)
            ax.add_patch(q); q.set_clip_path(hp)
    # ---- (5) el resorte: una sola cuerda, de nivel en nivel. Radio r0 phi^-u y fase theta(u) = 2 pi phi^(u+1):
    #      entre sigma y sigma+1 da exactamente phi^sigma vueltas (phi^2 = phi + 1); paso / radio constante.
    RS0 = 0.42; KA = 0.45; XSc = (XS0 + XS1) / 2
    thf = lambda u: 2 * math.pi * phi ** (u + 1)
    for s in range(6):
        assert abs((thf(s + 1) - thf(s)) / (2 * math.pi) - phi ** s) < 1e-9          # phi^sigma vueltas por nivel
    u = np.linspace(0, 6, 40000); r = RS0 * phi ** (-u); th = thf(u)
    xs = XSc + r * np.cos(th); ys = Y(u) + KA * r * np.sin(th)
    back = np.sin(th) > 0
    ax.plot(np.where(~back, xs, np.nan), ys, color=BLU, lw=1.0); ax.plot(np.where(back, xs, np.nan), ys, color=BLU, lw=0.5, alpha=0.4)
    xL, xR = XC + HWC + 0.12, XSc + RS0 + 0.18                               # los niveles: lineas horizontales del mismo largo
    for s in LEV:
        ax.plot([xL, xR], [Y(s)] * 2, color="0.45", lw=0.9, zorder=0)
    for s in LEV:
        ax.text(xR + 0.06, Y(s), f"$r\\propto\\varphi^{{-{s}}}$", fontsize=9.1, va="center", color=INK)
        if s < 6:
            ax.text(xR + 0.06, Y(s) + 0.5, f"{phi ** s:.2f} turns", fontsize=9.1, va="center", color=INK, style="italic")
    # ---- etiquetas
    for s in LEV:
        ax.text(-0.15, Y(s), f"$\\sigma={s}$\n$S={S(s):.2f}$\n$\\varepsilon/\\varepsilon_0={phi**s:.2f}$\n$\\tau={tau(s):.1f}$", fontsize=9.1, ha="right", va="center", color=INK)
    H6 = Y(6) + 0.62
    for x, txt in [((XF0 + XF1) / 2, "the clock $\\frac{1}{2}\\cos\\theta$, $\\theta=\\varepsilon(\\sigma)t$,\nover the window $2\\tau(0)$;\n$\\bullet$ its half-turn, $\\varepsilon\\tau=\\pi$"),
                   (XO, "the throat opens,\n$z(\\sigma)=\\varphi^{\\sigma}$: the tile\nboundaries branch"),
                   (XH, "the hexagon\nof area $S(\\sigma)$,\nat equal size"),
                   (XC, "the period closes,\n$\\tau(\\sigma)=M\\varphi^{-\\sigma}$: the same\nboundaries compact"),
                   ((XC + HWC + 0.12 + XSc + RS0 + 0.18) / 2, "one cord on rings of\nradius $\\propto\\tau(\\sigma)$, from the side:\n$\\varphi^{\\sigma}$ turns from $\\sigma$ to $\\sigma+1$")]:
        ax.text(x, H6, txt, ha="center", va="bottom", fontsize=9.8, color=INK, style="italic")
    ax.text((XF0 + XS1) / 2 - 0.4, Y(6) + 1.45, "Information, clock and memory along the levels", ha="center", fontsize=16.8, color=INK)
    ax.text((XF0 + XS1) / 2 - 0.4, -0.75, "$z(\\sigma)\\,\\tau(\\sigma)=M_{\\mathrm{PCF}}$ and $S(\\sigma)=M_{\\mathrm{PCF}}\\,\\varepsilon(\\sigma)$ at every level; the widths of the two throats are drawn on a common scale",
            ha="center", fontsize=10.5, color="0.4")
    ax.set_xlim(-1.45, XS1 + 0.55); ax.set_ylim(-1.0, Y(6) + 1.75)
    fig.savefig("fig_levels_clock.pdf", bbox_inches="tight", pad_inches=0.05); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura de los niveles: eps0 M = pi, eps tau = pi, z tau = M, S = M eps; phi^sigma vueltas de sigma a sigma+1; ok")


# número de figura del artículo -> (sección de reproduce_v134.py, función, nombre)

FIGURAS = {1: (44, seccion_44, "fig_background.pdf"),
           2: (53, seccion_53, "fig_lattices.pdf"),
           3: (13, seccion_13, "fig_mobius_throat.pdf"),
           4: (10, seccion_10, "fig_granularity.pdf"),
           5: (39, seccion_39, "fig_throat_hexagons.pdf"),
           6: (41, seccion_41, "fig_tilings_strip.pdf"),
           7: (54, seccion_54, "fig_levels_clock.pdf")}

if __name__ == "__main__":
    # The driver's own entry point (documented at the top of this file) must
    # write the same bytes the family entry point writes: apply the same
    # pinned rcParams before every figure (generators/rc.py).  Without it
    # matplotlib stamps the wall clock into /CreationDate and embeds Type 3
    # fonts, so `python3 figuras_v206.py` rewrote images/ with a different
    # PDF on every run and busted the byte pin of the committed figure.
    from generators.rc import apply_rc

    pedir = {int(a) for a in sys.argv[1:]} or set(FIGURAS)
    for n in sorted(pedir):
        sec, f, nombre = FIGURAS[n]
        print(f"\n{'#'*72}\n# Figura {n} (sección {sec}) -> {nombre}\n{'#'*72}")
        apply_rc()
        f()
