"""Loteca 1280 (meio de semana, apuracao 05/11). Base: cotas medias Vovoteca 'Bolsa' 02/11/26.
Normalizacao Shin (base), proporcional e potencia. Jogos independentes (premissa).
Ajustes registrados com fonte em AJ."""
import itertools, math
N=["Sao Paulo x Corinthians","Athletico x Vasco","Flamengo x Gremio","Dortmund x Betis","Lens x Como",
"Porto x Napoli","Leipzig x Man City","Slavia x Arsenal","Botafogo x Atletico-MG","Milan x Ferencvaros",
"Anderlecht x Salzburg","C.Palace x Hoffenheim","R.Sociedad x Lyon","Sparta x Bournemouth"]
L="1X2"
ODDS=[(2.16,3.00,3.50),(2.05,3.50,3.25),(1.18,6.66,12.0),(1.68,4.00,4.25),(2.85,3.80,2.14),(2.16,3.50,3.00),
(5.00,4.50,1.52),(9.00,5.00,1.30),(1.94,3.60,3.50),(1.30,5.33,8.00),(1.86,3.75,3.60),(1.88,3.80,3.50),(1.85,3.66,3.75),(5.50,4.50,1.48)]

def prop(o): q=[1/x for x in o]; s=sum(q); return [x/s for x in q]
def shin(o):
    q=[1/x for x in o]; B=sum(q); lo,hi=0.0,0.4
    for _ in range(100):
        z=(lo+hi)/2
        p=[(math.sqrt(z*z+4*(1-z)*qi*qi/B)-z)/(2*(1-z)) for qi in q]
        if sum(p)>1: lo=z
        else: hi=z
    s=sum(p); return [x/s for x in p]
def power(o):
    lo,hi=1.0,2.0
    for _ in range(100):
        k=(lo+hi)/2; s=sum((1/x)**k for x in o)
        if s>1: lo=k
        else: hi=k
    p=[(1/x)**k for x in o]; s=sum(p); return [x/s for x in p]
def norm(v): s=sum(v); return [x/s for x in v]

SHIN=[shin(o) for o in ODDS]; PROP=[prop(o) for o in ODDS]; POW=[power(o) for o in ODDS]
# Ajustes (p.p. somados apos Shin), com motivo
AJ={9:(+0.08,-0.02,-0.06),   # Atletico-MG relacionou reservas/base, titulares em BH p/ semi Copa do Brasil (O Tempo/Bolavip/Itatiaia 03-04/11) - posterior as cotas de 02/11
    3:(+0.02,-0.01,-0.01),   # Gremio sem Weverton e C.Vinicius (suspensos), semi CdB sabado, possivel rodizio (Trivela/CartaCapital)
    6:(+0.02,0.0,-0.02),     # Napoli: 7 fora + De Bruyne/Hojlund duvida (UEFA 03/11) - parte ja no preco
    10:(-0.03,+0.015,+0.015),# Milan sem Maignan (suspenso), Gabbia, Tomori, Saelemaekers, Loftus-Cheek; Ferencvaros invicto 9 pts (footballpredictions.com)
    14:(+0.01,+0.02,-0.03)}  # Bournemouth com rodizio previsto (Vavel 03/11); Sparta forte em casa, mas sem Mercado
ADJ=[norm([max(0.01,SHIN[i][j]+AJ.get(i+1,(0,0,0))[j]) for j in range(3)]) for i in range(14)]
D115=[norm([p[0],p[1]*1.15,p[2]]) for p in ADJ]
SHRINK=[[0.8*p[j]+0.2*b for j,b in enumerate((0.45,0.26,0.29))] for p in ADJ]
SC={"Ajustado (base)":ADJ,"Shin sem ajuste":SHIN,"Proporcional":PROP,"Potencia":POW,"Empate x1,15":D115,"Encolhido 20%":SHRINK}

def top(p,k): return sorted(sorted(range(3),key=lambda i:-p[i])[:k])
def card(P,S,k,base=None):
    B=base or P
    return [top(B[i],k if i in S else 1) for i in range(14)]
def metr(P,c):
    C=[sum(P[i][j] for j in c[i]) for i in range(14)]
    p14=math.prod(C); ge13=p14*(1+sum((1-x)/x for x in C))
    e13=p14*(sum(len(c[i])-1 for i in range(14))+sum(len(c[i])*(1-C[i])/C[i] for i in range(14)))
    return p14,ge13,e13
def ncomb(c): return math.prod(len(x) for x in c)
def fmt(c): return " ".join(f"{i+1}:{''.join(L[j] for j in c[i])}" for i in range(14))

print("== Probabilidades por jogo (Shin | Ajustado) ==")
for i in range(14):
    s=SHIN[i]; a=ADJ[i]; srt=sorted(a,reverse=True)
    marg=sum(1/x for x in ODDS[i])-1
    print(f"{i+1:2} {N[i]:24} margem {marg*100:4.1f}% Shin {[round(x*100) for x in s]} Aj {[round(x*100) for x in a]} seco {L[top(a,1)[0]]} {srt[0]*100:.0f}% duplo {''.join(L[j] for j in top(a,2))} {100*(srt[0]+srt[1]):.0f}% ganho duplo {srt[1]*100:.0f}pp gap2-3 {100*(srt[1]-srt[2]):.0f}")

print("\n== Otimos por cenario ==")
best={}
for nm,P in SC.items():
    for n,k,lab in [(6,2,"A"),(5,3,"B")]:
        r=sorted(itertools.combinations(range(14),n),key=lambda S:-metr(P,card(P,S,k))[0])[:3]
        print(nm,lab,[([i+1 for i in S],round(metr(P,card(P,S,k))[0]*100,3)) for S in r])
        best[(nm,lab)]=r[0]

# Cartoes candidatos (cobertura pelo cenario ajustado)
cands={}
for n,k,lab in [(6,2,"A"),(5,3,"B")]:
    sets=set(best[(nm,lab)] for nm in SC)
    for S in sets: cands[(lab,S)]=card(ADJ,S,k)
print("\n== Maximin entre cenarios ==")
for (lab,S),c in sorted(cands.items()):
    vals=[metr(P,c)[0] for P in SC.values()]
    print(lab,[i+1 for i in S],fmt(c),ncomb(c),"comb | P14 por cenario",[f"{v*100:.3f}" for v in vals],"min",f"{min(vals)*100:.3f}")

def show(lab,c,cost):
    print(f"\n{lab}: {fmt(c)} | {ncomb(c)} comb, R$ {cost}")
    for nm,P in SC.items():
        p14,ge13,e13=metr(P,c)
        print(f"  {nm:16} P14 {p14*100:.3f}% (1 em {1/p14:.0f})  P>=13 {ge13*100:.2f}%  E[#13] {e13:.3f}")
return_cards={}

T=[0,1,2]
def mk(trip=(),dup={}):
    return [T if i+1 in trip else (dup[i+1] if i+1 in dup else top(ADJ[i],1)) for i in range(14)]
V={
 "A1 (otimo, pares do modelo)": (mk(dup={1:[0,1],2:[0,2],5:[0,2],6:[0,2],11:[0,2],12:[0,2]}),128),
 "A2 (11 e 12 com 1X)":         (mk(dup={1:[0,1],2:[0,2],5:[0,2],6:[0,2],11:[0,1],12:[0,1]}),128),
 "A3 (2,11,12 com 1X)":         (mk(dup={1:[0,1],2:[0,1],5:[0,2],6:[0,2],11:[0,1],12:[0,1]}),128),
 "A4 (9 no lugar do 11)":       (mk(dup={1:[0,1],2:[0,2],5:[0,2],6:[0,2],9:[0,1],12:[0,2]}),128),
 "B1 (triplos 1,2,5,6,12)":     (mk(trip=(1,2,5,6,12)),486),
 "B2 (triplos 1,2,5,6,9)":      (mk(trip=(1,2,5,6,9)),486),
}
for lab,(c,cost) in V.items():
    assert ncomb(c)*2==cost,(lab,ncomb(c)); show(lab,c,cost)
# sensibilidade: margem do 5o triplo e do 6o duplo
print("\nDelta P14 base: B1 vs B2 = %.3f pp; A1 vs A4 = %.3f pp" % ((metr(ADJ,V['B1 (triplos 1,2,5,6,12)'][0])[0]-metr(ADJ,V['B2 (triplos 1,2,5,6,9)'][0])[0])*100,(metr(ADJ,V['A1 (otimo, pares do modelo)'][0])[0]-metr(ADJ,V['A4 (9 no lugar do 11)'][0])[0])*100))
# P de pelo menos 1 empate nos jogos simples de A1
c=V['A1 (otimo, pares do modelo)'][0]
pnx=math.prod(1-ADJ[i][1] for i in range(14) if 1 not in c[i])
print("A1: P(pelo menos 1 empate nos jogos/duplos sem X) = %.1f%%"%((1-pnx)*100))
print("Prob. de acertar todos os 8 secos de A1:", round(math.prod(ADJ[i][c[i][0]] for i in range(14) if len(c[i])==1)*100,2),"%")
