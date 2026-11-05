"""Atualizacao 04/11 manha com pesquisa: odds/modelos atualizados (Opta, Kalshi, BetMines, bet365)."""
import itertools, math, json
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'loteca_1280.py')).read().split('print("== Probabilidades')[0])
U=[list(p) for p in ADJ]
U[1]=norm([46,27,27])      # BetMines 02/11 22h33 / tips.gg
U[5]=norm([47,25,28])      # Porto encurtou p/ ~1,97; Opta 48,1/24,8/27,1; Kalshi 48
U[6]=norm([19,21,60])      # mercado ~62 + Opta 57,7 (media)
U[7]=norm([9,17,74])       # bet365 1,27; Kalshi 74
U[11]=norm([49,24,27])     # AfricaSoccer/22bet
U[12]=norm([53,24,23])     # bet365 1,80
U[13]=norm([15,22,63])     # bet365 6,50/4,33/1,50 + rodizio
SC2={"Atualizado 04/11":U,"Ajustado 02/11":ADJ,"Empate x1,15":[norm([p[0],p[1]*1.15,p[2]]) for p in U],"Encolhido 20%":[[0.8*p[j]+0.2*b for j,b in enumerate((0.45,0.26,0.29))] for p in U]}
for n,k,lab in [(6,2,"A"),(5,3,"B")]:
    r=sorted(itertools.combinations(range(14),n),key=lambda S:-metr(U,card(U,S,k))[0])[:4]
    print(lab,[([i+1 for i in S],round(metr(U,card(U,S,k))[0]*100,3)) for S in r])
T=[0,1,2]
def mk(trip=(),dup={}):
    return [T if i+1 in trip else (dup[i+1] if i+1 in dup else top(U[i],1)) for i in range(14)]
V={"A":mk(dup={1:[0,1],2:[0,2],5:[0,2],6:[0,2],11:[0,2],12:[0,2]}),
   "A2":mk(dup={1:[0,1],2:[0,2],5:[0,2],6:[0,2],11:[0,1],12:[0,1]}),
   "AP":mk(dup={1:[0,1],7:[1,2],9:[0,1],11:[0,1],12:[0,1],10:[0,1]}),
   "B":mk(trip=(1,2,5,6,12)),"B2":mk(trip=(1,2,5,6,11))}
for k,c in V.items():
    print(k,fmt(c),ncomb(c),[ (nm, round(metr(P,c)[0]*100,3), round(metr(P,c)[1]*100,2)) for nm,P in SC2.items()])
json.dump({"U":[[round(x*100) for x in p] for p in U]},open('u.json','w'))
print(json.load(open('u.json')))
