"""Esegue PROTOCOLLO_CROLLO_V3.md (commit 00df00f)."""
import json, sys, warnings
import numpy as np, pandas as pd
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
warnings.filterwarnings("ignore")
sys.path.insert(0, "src"); sys.path.insert(0, "scratch")
from crollo_finanziarie import ESTERNI, MISTE_MAX, PRIMA, finestra
from armor import store, indice_crollo as ic, grafico_indici as gi

X0 = ic.calcola_serie(); cal = X0.index; sp = X0["sp500"]
FAM = [c for c in X0.columns if c.startswith("f") and c[1].isdigit() and "_" in c]
F0 = X0[FAM].copy()
# --- parti della formula di Gemini
spf = store.load("sp500").dropna(); spf = spf[~spf.index.duplicated()]
g = lambda sid, lag=1: ic._lag(store.load(sid).dropna(), lag).reindex(spf.index).ffill()
vix, vix3, skew = g("vix"), g("vix3m"), g("skew")
ter = (ic._pr_mobile(g("cape_m", 31)) + ic._pr_mobile(g("dgs10")) + ic._pr_mobile(g("baa10y"))) / 3
s20, s50 = spf / spf.rolling(20).mean() - 1, spf / spf.rolling(50).mean() - 1
ant = (ic._pr_mobile((s20 + s50) / 2) + ic._pr_mobile(vix / vix.rolling(60).mean()) + ic._pr_mobile(skew)) / 3
vol20 = spf.pct_change().rolling(20).std() * np.sqrt(252)
inn = (ic._pr_mobile(vix / vix3) + ic._pr_mobile(vol20) + ic._pr_mobile(vix.pct_change(5))) / 3
F1 = F0.copy(); F1["g_terreno"], F1["g_anticipo"], F1["g_innesco"] = ter.reindex(cal), ant.reindex(cal), inn.reindex(cal)
# --- dati nuovi
def pctx(s): return ic._pct(s.dropna())
def lagcal(s, lag=1): return ic._lag(s.dropna(), lag).reindex(cal).ffill()
N = pd.DataFrame(index=cal)
N["n_vix9d"] = lagcal(pctx(store.load("cboe_vix9d_close") / store.load("cboe_vix").reindex(store.load("cboe_vix9d_close").index).ffill() if False else store.load("cboe_vix9d_close")))
v9 = store.load("cboe_vix9d_close").dropna(); vx = store.load("vix").dropna().reindex(v9.index).ffill()
N["n_vix9d"] = lagcal(pctx(v9 / vx))
N["n_vvix"] = lagcal(pctx(store.load("cboe_vvix_vvix")))
N["n_ciss"] = pd.concat([lagcal(pctx(store.load(f"bce_ciss_contr_{k}"))) for k in ("banche", "monetario", "azioni", "obbligazioni", "cambi")], axis=1).mean(axis=1)
sov = store.load("bce_sov_area_euro_pesata").dropna()
N["n_sov"] = (lagcal(pctx(sov)) + lagcal(pctx(sov - sov.shift(20)))) / 2
for nome, sid in (("n_mom", "ff_momentum_mom"), ("n_smb", "ff_fattori3_smb"), ("n_hml", "ff_fattori3_hml")):
    s = store.load(sid).dropna() / 100; N[nome] = lagcal(pctx(s.rolling(20).sum()))
ind = pd.concat([store.load(f).dropna() for f in [p.stem for p in (ic.DATA / "series").glob("ff_settori49_*.csv")]], axis=1)
N["n_disp49"] = lagcal(pctx(ind.rolling(20).sum().std(axis=1)))
F2 = F1.join(N)

# --- etichette
c = sp.to_numpy()
fm10 = pd.concat([sp.shift(-i) for i in range(1, 11)], axis=1).min(axis=1)
Ya = ((fm10 / sp - 1) <= -0.04).astype(float); Ya[fm10.isna()] = np.nan
fm60 = pd.concat([sp.shift(-i) for i in range(1, 61)], axis=1).min(axis=1)
picco = sp.rolling(252, min_periods=60).max()
Yb = ((fm60 / picco - 1) <= -0.10).astype(float); Yb[fm60.isna()] = np.nan

def prepara(F, logit):
    M = F.copy()
    return (M.fillna(50.0) / 100.0) if logit else (M / 100.0)

def walk(F, target, kind):
    logit = kind == "L"; M = prepara(F, logit); y = target
    out = pd.Series(np.nan, index=cal)
    for anno in range(2001, cal[-1].year + 1):
        ini = pd.Timestamp(f"{anno}-01-01"); i0 = cal.searchsorted(ini)
        if i0 >= len(cal): break
        fin = pd.Timestamp(f"{anno + 1}-01-01"); i1 = cal.searchsorted(fin)
        tr = np.arange(0, max(0, i0 - 70))
        tr = tr[(~np.isnan(y.to_numpy()[tr])) & (cal[tr] >= "1990-01-02")]
        if logit: tr = tr[~M.iloc[tr].isna().any(axis=1).to_numpy()]
        if len(tr) < 1500: continue
        if logit: mod = LogisticRegression(C=0.5, max_iter=500)
        else: mod = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=150, min_samples_leaf=200, l2_regularization=1.0, random_state=0)
        cols = M.columns[M.iloc[tr].notna().sum() > 200]   # colonne senza dati nell'addestramento: nessuna informazione (come NaN)
        mod.fit(M.iloc[tr][cols].to_numpy(), y.to_numpy()[tr].astype(int))
        te = np.arange(i0, min(i1, len(cal)))
        out.iloc[te] = mod.predict_proba(M.iloc[te][cols].to_numpy())[:, 1]
    return out

def pexp(s):   # percentile espanso da 2001
    return s.dropna().expanding(min_periods=252).rank(pct=True).reindex(cal)

def scala(p):
    q = pexp(p) if p.name != "pct" else p
    idx = pd.Series(np.nan, index=cal)
    for a, b, lo, hi in ic.TRATTI:
        m = (q >= a) & (q < b); idx[m] = lo + (q[m] - a) / (b - a) * (hi - lo)
    return idx.clip(1, 100)


base = X0["punteggio"]
def costruisci(lagc):
    cape = g("cape_m", lagc)
    ter_ = (ic._pr_mobile(cape) + ic._pr_mobile(g("dgs10")) + ic._pr_mobile(g("baa10y"))) / 3
    T = ter_.reindex(cal).fillna(50); A = ant.reindex(cal).fillna(50)
    return (0.60 * base + 0.40 * A) * (0.65 + 0.70 * T / 100.0)
def pc(s):
    s = s.copy(); q_ = s[s.index >= "2001-01-01"].expanding(min_periods=252).rank(pct=True).reindex(cal); return q_
rv2 = costruisci(31); pV = pc(rv2); pO = pc(base); pR = pc(ic.punteggio_rapido().reindex(cal))
T2p = pd.concat([pV, pR], axis=1).max(axis=1)
SC = {f"P{n}": T2p.rolling(n, min_periods=n).min() for n in (3, 5, 8)}
SC["RIF_vecchio"] = pO; SC["T2"] = T2p
for k in SC: SC[k] = SC[k].rename("pct")
IDX = {n: scala(s) for n, s in SC.items()}
calmo, _ = gi._maschere(); calmo = calmo.reindex(cal).fillna(False).astype(bool)
fuori = finestra(cal, ESTERNI)
for dd in MISTE_MAX:
    pos = cal.searchsorted(pd.Timestamp(dd)); fuori.iloc[max(0, pos - PRIMA):min(len(cal), pos + 180)] = True
dd_ora = sp / picco - 1
PK = [cal.searchsorted(pd.Timestamp(p)) for p in ("2018-01-26", "2018-09-20", "2022-01-03", "2023-02-02", "2024-07-16")]
S = sp.to_numpy()
def auc_y(v, y, mask):
    m = mask & v.notna() & y.notna()
    a = v[m].to_numpy(); yy = y[m].to_numpy().astype(int)
    if yy.sum() < 5 or (1 - yy).sum() < 5: return np.nan
    r = rankdata(a); n1 = yy.sum(); n0 = len(yy) - n1
    return float((r[yy == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
sel = (cal >= "2001-01-01") & (cal <= "2014-12-31"); ver = cal >= "2015-01-01"
selm, verm = pd.Series(sel, index=cal), pd.Series(ver, index=cal)
res = {}
for n, v in IDX.items():
    r = {"auc_a_sel": auc_y(v, Ya, selm), "auc_b_sel": auc_y(v, Yb, selm), "auc_a_ver": auc_y(v, Ya, verm), "auc_b_ver": auc_y(v, Yb, verm)}
    r["punteggio_scelta"] = np.nanmean([r["auc_a_sel"], r["auc_b_sel"]])
    pre = pd.Series(False, index=cal)
    for p in PK: pre.iloc[max(0, p - 9):p + 1] = True
    cm_ver = calmo & verm
    r["stacco_ver"] = float(v[pre].mean() - v[cm_ver].mean()); r["media_calmi_ver"] = float(v[cm_ver].mean())
    raw = SC[n]; thr = float(raw[calmo & selm].dropna().quantile(0.95))
    al = (raw >= thr).to_numpy()
    r["falsi_ver_%"] = float((raw >= thr)[cm_ver].mean() * 100)
    prot = []
    for p in PK:
        lo, hi = max(0, p - 10), min(len(cal) - 1, p + 40); fin = al[lo:hi + 1]
        if fin.any():
            t = lo + int(np.argmax(fin)); mn = S[p:p + 61].min()
            prot.append(float(np.clip((S[t] - mn) / (S[p] - mn), 0, 1)) if S[p] > mn else 0.0)
        else: prot.append(0.0)
    r["protezione_ver"] = float(np.mean(prot))
    ok = (~fuori) & Yb.notna() & v.notna() & verm
    def rate(m):
        y = Yb[m]; return float(y.mean() * 100) if len(y) > 20 else np.nan
    t = {"vicino_verde": rate(ok & (dd_ora > -0.02) & (v < 41)), "vicino_giallo": rate(ok & (dd_ora > -0.02) & (v >= 41)),
         "mid_verde": rate(ok & (dd_ora <= -0.02) & (dd_ora > -0.07) & (v < 41)), "mid_giallo": rate(ok & (dd_ora <= -0.02) & (dd_ora > -0.07) & (v >= 41)),
         "tutti_verde": rate(ok & (v < 41)), "tutti_giallo": rate(ok & (v >= 41))}
    r["tabella_ver"] = t
    r["rapporti_ver"] = {"tutti": t["tutti_giallo"] / t["tutti_verde"], "mid": t["mid_giallo"] / t["mid_verde"], "vicino": t["vicino_giallo"] / t["vicino_verde"]}
    res[n] = r

mv = ver & ~np.isnan(Ya.to_numpy()); names = [k for k in SC if k.startswith("P")]
vinc = max(names, key=lambda n: res[n]["punteggio_scelta"])
v_ = rankdata(IDX[vinc].to_numpy()[mv]); yv = Ya.to_numpy()[mv].astype(int); rng = np.random.default_rng(11); mx = []
for _ in range(300):
    k = int(rng.integers(250, len(yv) - 250)); ys = np.roll(yv, k); n1 = ys.sum(); n0 = len(ys) - n1
    mx.append((v_[ys == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
barra = float(np.percentile(mx, 95)); o = res["RIF_vecchio"]; w = res[vinc]
crit = {"i_auc": bool(w["auc_a_ver"] - o["auc_a_ver"] >= 0.03 and w["auc_a_ver"] > barra),
        "ii_tabella": bool(w["rapporti_ver"]["tutti"] >= 2 and w["rapporti_ver"]["mid"] >= 1.5 and w["rapporti_ver"]["vicino"] >= 1.3),
        "iii_stacco": bool(w["stacco_ver"] - o["stacco_ver"] >= 5), "iv_falsi": bool(w["falsi_ver_%"] - o["falsi_ver_%"] <= 1),
        "v_protezione": bool(w["protezione_ver"] - o["protezione_ver"] >= 0.10)}
from armor import concordanza as cz
cz.NOMI.clear(); cz.NOMI.update({n: n for n in IDX})
dz = cz.calcola(dict(IDX))["riassunto"]
critC = {}
for n in names:
    r_ = res[n]; z = dz.get(n, {})
    critC[n] = {"c1_stacco": bool(r_["stacco_ver"] >= 3), "c2_falsi": bool(r_["falsi_ver_%"] <= 5.0), "c3_auc": bool(r_["auc_a_ver"] >= 0.695),
                "c4_registro": bool(z.get("prima_del_picco", 0) >= 8 and z.get("falsi_allarmi", 999) <= 65), "registro": z}
passano = [n for n in names if all(v for k, v in critC[n].items() if k.startswith("c"))]
vincC = passano[0] if passano else None
print("CRITERI C", {n: {k: v for k, v in c.items() if k != "registro"} for n, c in critC.items()}, "passano", passano)
for n in names + ["T2", "RIF_vecchio"]: print(n, dz.get(n))
critB = {}
oggi = {n: round(float(IDX[n].dropna().iloc[-1]), 1) for n in IDX}
json.dump({"vincitore": vinc, "barra": barra, "criteri": crit, "criteri_C": critC, "passano_C": passano, "passa": all(crit.values()), "oggi": oggi, "risultati": res}, open("scratch/crollo_persistenza_esito.json", "w"), indent=1, default=float)
print("vincitore", vinc, "barra", round(barra, 3), crit, "oggi", oggi)
for nn in names + ["RIF_vecchio"]:
    r = res[nn]; print(f"{nn:12s} scelta {r['punteggio_scelta']:.3f} | ver AUC a {r['auc_a_ver']:.3f} b {r['auc_b_ver']:.3f} | stacco {r['stacco_ver']:+.1f} | falsi {r['falsi_ver_%']:.1f}% | prot {r['protezione_ver']:.2f} | rapp {', '.join(f'{k} {v:.2f}' for k, v in r['rapporti_ver'].items())}")
