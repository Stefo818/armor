"""Registro delle concordanze e discordanze fra gli indici di rischio e la realta' (26/11/2026, aggiornato a ogni calcolo giornaliero).
Per ogni calo importante dell'S&P 500 (picco seguito da un ribasso di almeno l'8% entro 40 sedute) dice, per ogni indice: cosa segnava 10 sedute prima del picco,
sul picco e a +5 e +10, se e quando e' scattato l'avviso (da 60 in su) e quanta parte della discesa restava ancora. Poi elenca i falsi allarmi
(tratti sopra 60 dopo i quali non c'e' stato un calo di almeno il 5% nelle 40 sedute successive) e riassume per indice. Serve a capire DOVE e PERCHE' sbaglia."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from . import store
from .config import DATA

FILE = DATA / "concordanza.json"
SOGLIA = 60
NOMI = {"crollo": "Crollo (attuale)", "crollo_v2b": "Formula di Gemini", "crollo_k3": "Gemini + attuale", "crollo_k4": "Gemini + attuale + allarme veloce",
        "crollo_rapido": "Allarme veloce", "crollo_t1": "Doppia conferma", "crollo_t2": "Allerta precoce", "crollo_conf": "Allerta precoce (confermata)", "crollo_g1": "Indice unificato di Gemini"}


def picchi(sp: pd.Series) -> list[int]:
    v = sp.to_numpy()
    out = []
    for s in range(60, len(v) - 40):
        if v[s] >= v[s - 60:s + 41].max() and v[s + 1:s + 41].min() <= v[s] * 0.92:
            if not out or s - out[-1] > 40:
                out.append(s)
    return out


def calcola(ser: dict[str, pd.Series]) -> dict:
    sp = store.load("sp500").dropna()
    sp = sp[~sp.index.duplicated()]
    cal = sp.index
    pk = picchi(sp)
    idx = {k: ser[k].reindex(cal) for k in NOMI if k in ser}
    ini = max(v.first_valid_index() for v in idx.values())   # stesso periodo per tutti: i confronti sono alla pari (dal 2002)
    idx = {k: v.where(v.index >= ini) for k, v in idx.items()}
    pk = [s for s in pk if cal[s] >= ini]
    ep = []
    for s in pk:
        fine = s + 1 + int(np.argmin(sp.to_numpy()[s + 1:s + 41]))
        prof = float(sp.iloc[fine] / sp.iloc[s] - 1) * 100
        r = {"picco": str(cal[s].date()), "minimo": str(cal[fine].date()), "calo_%": round(prof, 1), "indici": {}}
        for k, v in idx.items():
            a = v.iloc[max(0, s - 10):fine + 1]
            if a.dropna().empty or np.isnan(v.iloc[s]):
                continue
            ab = a[a >= SOGLIA]
            if len(ab):
                t = cal.get_loc(ab.index[0])
                resta = (sp.iloc[t] - sp.iloc[fine]) / (sp.iloc[s] - sp.iloc[fine]) if sp.iloc[s] > sp.iloc[fine] else 0.0
                lead = int(t - s)
                esito = "prima del picco" if lead <= 0 else ("dopo il picco, con gran parte della discesa ancora da fare" if resta >= 0.5 else "tardi, a discesa avanzata")
            else:
                lead, resta, esito = None, 0.0, "nessun avviso"
            r["indici"][k] = {"10_prima": round(float(v.iloc[max(0, s - 10)]), 0), "sul_picco": round(float(v.iloc[s]), 0), "a_5": round(float(v.iloc[min(len(v) - 1, s + 5)]), 0),
                              "massimo": round(float(a.max()), 0), "avviso_sedute_dal_picco": lead, "discesa_ancora_da_fare": round(float(resta), 2), "esito": esito}
        ep.append(r)
    falsi, vere = {k: [] for k in idx}, {k: 0 for k in idx}
    c = sp.to_numpy()
    for k, v in idx.items():
        on = (v >= SOGLIA).to_numpy()
        i = 0
        while i < len(on):
            if on[i] and (i == 0 or not on[i - 1]):
                j = i
                while j < len(on) and on[j]:
                    j += 1
                if j - i >= 3 and i + 40 < len(c):
                    calo = float(c[i + 1:i + 41].min() / c[i] - 1) * 100
                    if calo <= -5:
                        vere[k] += 1
                    else:
                        falsi[k].append({"da": str(cal[i].date()), "sedute": int(j - i), "calo_dopo_%": round(calo, 1)})
                i = j
            else:
                i += 1
    riassunto = {}
    for k in idx:
        es = [e["indici"][k] for e in ep if k in e["indici"]]
        if not es:
            continue
        n = len(es)
        riassunto[k] = {"nome": NOMI[k], "episodi": n, "prima_del_picco": sum(e["esito"] == "prima del picco" for e in es),
                        "dopo_con_discesa_da_fare": sum(e["esito"].startswith("dopo") for e in es), "tardi": sum(e["esito"].startswith("tardi") for e in es),
                        "nessun_avviso": sum(e["esito"] == "nessun avviso" for e in es), "protezione_media": round(float(np.mean([e["discesa_ancora_da_fare"] for e in es])), 2),
                        "tratti_utili": vere[k], "falsi_allarmi": len(falsi[k])}
    return {"data": str(cal[-1].date()), "soglia": SOGLIA, "episodi": ep, "riassunto": riassunto, "falsi_ultimi": {k: v[-6:] for k, v in falsi.items()}}


def scrivi(ser: dict[str, pd.Series], log=print) -> dict:
    d = calcola(ser)
    FILE.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    log("[concordanza] " + " · ".join(f"{v['nome']}: {v['prima_del_picco']}/{v['episodi']} prima, {v['nessun_avviso']} mai, {v['falsi_allarmi']} falsi" for v in d["riassunto"].values()))
    return d
