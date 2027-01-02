"""Retrato do Polymarket (API pública gamma-api, sem login) para os jogos de um concurso.

Mostra ponto médio, spread e volume de cada resultado. Spread alto e volume perto de zero
= preço pouco confiável. Uso: python3 scripts/polymarket.py (editar Q com os jogos).
"""
import json, subprocess, sys, urllib.parse
Q={1:"Barcelona Atletico Madrid",2:"Real Sociedad Real Madrid",3:"Brentford Arsenal",4:"Newcastle Manchester United",5:"Chelsea Crystal Palace",6:"Liverpool Sunderland",7:"Manchester City Leeds",8:"Athletico Paranaense Sao Paulo",9:"Cruzeiro Internacional",10:"Gremio Mirassol",11:"Bragantino Fluminense",12:"Remo Corinthians",13:"Santos Botafogo",14:"Vasco Vitoria"}
def get(u):
    r=subprocess.run(["curl","-s","--compressed","--max-time","25",u],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except Exception: return None
for n in sorted(Q):
    d=get("https://gamma-api.polymarket.com/public-search?q="+urllib.parse.quote(Q[n])+"&limit_per_type=6&events_status=active")
    evs=(d or {}).get("events") or []
    best=None
    for e in evs:
        if "2026-11-2" in (e.get("slug") or "") and len(e.get("markets") or [])>=3 and "more-markets" not in e.get("slug",""):
            best=e; break
    if not best: print(n,Q[n],"| sem mercado", [e.get("slug") for e in evs][:3]); continue
    out=[]
    for mk in best["markets"]:
        b,a=mk.get("bestBid"),mk.get("bestAsk")
        mid=(float(b)+float(a))/2 if b is not None and a is not None else None
        out.append((mk.get("groupItemTitle") or mk.get("question"), mid, mk.get("spread"), mk.get("volumeNum") or mk.get("volume")))
    print(n,best["slug"],"|"," ; ".join(f"{t}: {None if m is None else round(m*100,1)} sp={s} vol={v}" for t,m,s,v in out))
