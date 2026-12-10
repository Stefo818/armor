import sys, json, warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"src")
import numpy as np, pandas as pd
from scipy.stats import rankdata
from armor import status_index as si, store, concordanza as cz, grafico_indici as gi
ser = si.calcola(); ser["armor"] = store.load("armor_index").dropna()
print([k for k in ser if k in ("armor","sovr","bolla","cred","sacc","a_paura","a_stress","a_ciclo")])
sp = store.load("sp500").dropna(); sp = sp[~sp.index.duplicated()]; cal = sp.index
KEYS = ["crollo","crollo_v2b","crollo_k3","crollo_k4","crollo_rapido","crollo_t1","crollo_t2","crollo_g1","minimi","stato","super","sea","sa_fin","sa_eco","sa_costi","sa_fam","armor","sovr","bolla","cred"]
KEYS = [k for k in KEYS if k in ser]
idx = {k: ser[k].reindex(cal).ffill(limit=5) for k in KEYS}
ini = pd.Timestamp("2002-01-07")
c = sp.to_numpy()
fm10 = pd.concat([sp.shift(-i) for i in range(1, 11)], axis=1).min(axis=1); Ya = ((fm10/sp-1) <= -0.04).astype(float); Ya[fm10.isna()] = np.nan
fm60 = pd.concat([sp.shift(-i) for i in range(1, 61)], axis=1).min(axis=1); pk = sp.rolling(252, min_periods=60).max()
Yb = ((fm60/pk-1) <= -0.10).astype(float); Yb[fm60.isna()] = np.nan
fm40 = pd.concat([sp.shift(-i) for i in range(1, 41)], axis=1).min(axis=1); Yc = ((fm40/sp-1) <= -0.05).astype(float); Yc[fm40.isna()] = np.nan
def auc(v, y, m):
    ok = m & v.notna() & y.notna(); a = v[ok].to_numpy(); yy = y[ok].to_numpy().astype(int)
    if yy.sum() < 5: return np.nan
    r = rankdata(a); n1 = yy.sum(); n0 = len(yy)-n1
    return float((r[yy==1].sum()-n1*(n1+1)/2)/(n1*n0))
sel = pd.Series((cal >= ini) & (cal <= "2014-12-31"), index=cal); ver = pd.Series(cal >= "2015-01-01", index=cal)
# concordanza su un insieme esteso
NOM = dict(cz.NOMI); 
for k in KEYS: NOM.setdefault(k, gi.NOMI.get(k, k))
cz.NOMI.clear(); cz.NOMI.update({k: NOM[k] for k in KEYS})
d = cz.calcola({k: ser[k] for k in KEYS})
R = {}
for k in KEYS:
    v = idx[k]; s = d["riassunto"].get(k)
    if not s: continue
    on = (v >= 60)
    giorni_all = float(on[(cal >= ini)].mean()*100)
    falso_gg = float(((v >= 60) & (Yc == 0))[(cal >= ini) & Yc.notna()].sum() / max(1, (v >= 60)[(cal >= ini) & Yc.notna()].sum()) * 100)
    R[k] = {"nome": NOM[k], **s, "auc_a_sel": auc(v, Ya, sel), "auc_b_sel": auc(v, Yb, sel), "auc_a_ver": auc(v, Ya, ver), "auc_b_ver": auc(v, Yb, ver),
            "giorni_in_allarme_%": giorni_all, "allarmi_senza_calo_%": falso_gg, "oggi": float(v.dropna().iloc[-1])}
json.dump(R, open("scratch/classifica_indici_esito.json", "w"), ensure_ascii=False, indent=1, default=float)
for k, r in R.items():
    print(f"{k:14s} prima {r['prima_del_picco']:2d} dopo {r['dopo_con_discesa_da_fare']:2d} tardi {r['tardi']:2d} nessuno {r['nessun_avviso']:2d} prot {r['protezione_media']:.2f} falsi {r['falsi_allarmi']:3d}/{r['tratti_utili']:3d} | AUC a sel {r['auc_a_sel']:.3f} ver {r['auc_a_ver']:.3f} | b sel {r['auc_b_sel']:.3f} ver {r['auc_b_ver']:.3f} | gg allarme {r['giorni_in_allarme_%']:.0f}% falsi-gg {r['allarmi_senza_calo_%']:.0f}% oggi {r['oggi']:.0f}")
