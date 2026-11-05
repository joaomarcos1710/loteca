"""Loteca 1278 - fechamento 27/10 21h30. A (6 duplos), B (5 triplos), 4 triplos (escolhido), bolao 6 triplos. Jogos independentes (premissa)."""
import itertools, math
N=["Santos x Palmeiras","Fluminense x Inter","Bragantino x Chape","Milan x Bologna","Parma x Udinese",
"Venezia x Inter","Man City x Brighton","Fulham x C.Palace","Sunderland x Brentford","Monza x Napoli",
"Bournemouth x A.Villa","Bahia x Sao Paulo","Remo x Botafogo","Genoa x Juventus"]
L="1X2"
# Base final: Guia favoritos 27/10 15h00 (mercado sem margem)
GUIA=[(31,28,42),(52,26,22),(76,15,9),(59,24,17),(32,30,38),(12,16,72),(60,21,19),(53,24,24),(28,26,46),(22,23,55),(42,27,32),(48,26,26),(34,27,40),(18,25,57)]
# Anterior: Guia palpites 27/10 08h28
GUIA_ANT=[(30,28,42),(52,26,22),(76,15,9),(59,24,17),(32,30,38),(12,16,72),(60,21,19),(53,23,24),(28,26,46),(22,23,55),(41,27,32),(48,26,26),(34,27,39),(18,25,57)]
# Relatorio 25/10
GUIA_2510=[(35,29,36),(50,27,23),(76,15,9),(60,23,17),(32,30,38),(11,15,74),(58,22,20),(53,23,24),(25,26,49),(21,23,56),(43,26,31),(46,27,27),(35,26,39),(16,24,60)]
CLUBE=[(3.00,3.30,2.27),None,(1.28,5.40,9.00),(1.60,3.92,5.45),(2.92,3.14,2.49),(7.50,5.50,1.34),(1.65,4.20,4.40),None,(3.45,3.58,2.00),(4.32,3.88,1.75),(2.25,3.50,2.98),None,(2.74,3.50,2.35),None]
def norm(v): s=sum(v); return [x/s for x in v]
base=[norm(g) for g in GUIA]; ant=[norm(g) for g in GUIA_ANT]; r25=[norm(g) for g in GUIA_2510]
clube=[norm([1/o for o in c]) if c else base[i] for i,c in enumerate(CLUBE)]
draw115=[norm([p[0],p[1]*1.15,p[2]]) for p in base]
shrink=[[0.8*p[j]+0.2*b for j,b in enumerate((0.45,0.26,0.29))] for p in base]
SC={"base 27/10 15h":base,"Guia 27/10 08h":ant,"Clube 26/10":clube,"empate x1,15":draw115,"encolhido 20%":shrink}
def top(p,k): return sorted(sorted(range(3),key=lambda i:-p[i])[:k])
def card(P,S,k): return [top(P[i],k if i in S else 1) for i in range(14)]
def metr(P,c):
    C=[sum(P[i][j] for j in c[i]) for i in range(14)]
    p14=math.prod(C); ge13=p14*(1+sum((1-x)/x for x in C)); return p14,ge13
def ncomb(c): return math.prod(len(x) for x in c)
def opt(P,n,k): return max(itertools.combinations(range(14),n),key=lambda S:metr(P,card(P,S,k))[0])
def fmt(c): return " ".join(f"{i+1}:{''.join(L[j] for j in c[i])}" for i in range(14))
print("== Por jogo (base) ==")
for i,p in enumerate(base):
    s=sorted(p,reverse=True); print(f"{i+1:2} {N[i]:24} {[round(x*100) for x in p]} seco={L[top(p,1)[0]]} {s[0]:.3f} 2o-3o gap={s[1]-s[2]:.3f} duplo={''.join(L[j] for j in top(p,2))} {s[0]+s[1]:.3f}")
for nm,P in SC.items():
    SA=opt(P,6,2); SB=opt(P,5,3); S4=opt(P,4,3)
    a=metr(P,card(P,SA,2)); b=metr(P,card(P,SB,3)); t=metr(P,card(P,S4,3))
    print(f"\n[{nm}] A {[i+1 for i in SA]} {[''.join(L[j] for j in top(P[i],2)) for i in SA]} P14 {a[0]*100:.3f}% 1/{1/a[0]:.0f} P>=13 {a[1]*100:.2f}%")
    print(f"[{nm}] B {[i+1 for i in SB]} P14 {b[0]*100:.3f}% 1/{1/b[0]:.0f} P>=13 {b[1]*100:.2f}%")
    print(f"[{nm}] 4T {[i+1 for i in S4]} P14 1/{1/t[0]:.0f}")
T=[0,1,2]
def mk(trip=(),dup={},seco=None):
    c=[]
    for i in range(14):
        if i+1 in trip: c.append(T)
        elif i+1 in dup: c.append(dup[i+1])
        else: c.append(top(base[i],1) if seco is None else seco[i])
    return c
A_opt=mk(dup={1:[0,2],5:[0,2],9:[0,2],11:[0,2],12:[0,1],13:[0,2]})
A_opt12=mk(dup={1:[0,2],5:[0,2],9:[0,2],11:[0,2],12:[0,2],13:[0,2]})
A_rel=mk(dup={1:[0,2],2:[0,1],5:[0,2],11:[0,2],12:[0,1],13:[0,2]})
B_new=mk(trip=(1,5,9,11,13)); B_rel=mk(trip=(1,5,11,12,13))
T4=mk(trip=(1,5,11,13))
BOL=mk(trip=(1,5,8,10,11,13))
CARDS=[("A otimo (12=1X)",A_opt,128),("A otimo (12=12)",A_opt12,128),("A relatorio 25/10",A_rel,128),("B novo (triplo 9)",B_new,486),("B relatorio (triplo 12)",B_rel,486),("4T escolhido",T4,162),("Bolao 6T",BOL,1458)]
print("\n== Cartoes ==")
for lab,c,cost in CARDS:
    assert ncomb(c)*2==cost,(lab,ncomb(c))
    print(lab,fmt(c),ncomb(c),"comb R$",cost)
    for nm,P in SC.items():
        p=metr(P,c); print(f"   {nm:16} P14 {p[0]*100:.3f}% (1/{1/p[0]:.0f}) P>=13 {p[1]*100:.2f}%  P14/R$100 {p[0]*100/cost*100:.3f}pp")
    p=metr(r25,c); print(f"   {'Guia 25/10':16} P14 {p[0]*100:.3f}% (1/{1/p[0]:.0f})")
print("\n== Bolao: cota Joao ==")
for nm,P in SC.items():
    p=metr(P,BOL)[0]; print(f"{nm:16} P14 bolao {p*100:.3f}% 1/{1/p:.0f}; por R$100 do bolao {p*100/1458*100:.3f}pp; equivalente Joao (1/18) por R$100 pagos {p/18*100/109.34*100:.4f}pp; sem tarifa {p/18*100/81*100:.4f}pp")
print("\n== Top alternativas base ==")
for n,k,lab in [(6,2,"A"),(5,3,"B")]:
    r=sorted(itertools.combinations(range(14),n),key=lambda S:-metr(base,card(base,S,k))[0])[:4]
    for S in r: print(lab,[i+1 for i in S],"%.3f%%"%(metr(base,card(base,S,k))[0]*100))
