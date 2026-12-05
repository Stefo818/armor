"""Sentinella dell'accumulo: controlla ogni 6 ore che i dati continuino ad arrivare e avvisa sul telefono (ntfy) solo quando qualcosa si e' fermato.
1) ultima esecuzione riuscita dei lavori di accumulo (se in ritardo li fa ripartire da sola);
2) fonti che nell'ultimo giro non hanno dato nulla; 3) serie che hanno smesso di aggiornarsi (solo le NUOVE: quelle gia' ferme all'inizio sono la base);
4) dimensione del repository e archivi quasi pieni. Stato in data/sentinella_stato.json."""
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, "src")
REPO = os.environ.get("GITHUB_REPOSITORY", "Stefo818/armor")
STATO = Path("data/sentinella_stato.json")
SERIE = Path("data/series")
ORE_MAX = {"accumulo.yml": (60, "Accumulo dei dati"), "dtcc.yml": (60, "Archivio DTCC"), "daily.yml": (36, "Aggiornamento giornaliero")}


def gh(path: str, *args) -> object:
    r = subprocess.run(["gh", "api", path, *args], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


# dati che se un giorno salta NON si recuperano piu' (fotografie del momento): fonte -> (file, colonna con la data)
IRRECUPERABILI = {"Opzioni (catena e posizionamento)": ("data/opzioni_ext/*.csv", "data"), "Titoli di giornali e comunicati": ("data/testi/*.csv", "data"),
                  "Discussioni dei piccoli investitori": ("data/retail/*.csv", "data"), "Mercati di previsione": ("data/previsioni/*.csv", "data"),
                  "Patrimonio e premi degli ETF": ("data/etf_quote/*.csv", "data"), "Barre a 5 minuti": ("data/intraday/*/*.csv.gz", None)}


def copertura() -> tuple[dict, list]:
    """Per ogni fonte non recuperabile: prima/ultima data, giorni feriali mancanti nel mezzo (alcuni sono festivita' di Borsa) e se e' ferma da troppo."""
    out, ferme = {}, []
    oggi = pd.Timestamp(dt.date.today())
    for nome, (patt, col) in IRRECUPERABILI.items():
        giorni = set()
        for f in Path(".").glob(patt):
            try:
                if col is None:
                    giorni.add(pd.Timestamp(f.name.split(".")[0]).normalize())
                else:
                    giorni |= set(pd.to_datetime(pd.read_csv(f, usecols=[col])[col], errors="coerce").dropna().dt.normalize())
            except Exception:  # noqa: BLE001
                continue
        if not giorni:
            continue
        a, b = min(giorni), max(giorni)
        attesi = pd.bdate_range(a, b)
        buchi = [str(d.date()) for d in attesi if d not in giorni]
        out[nome] = {"da": str(a.date()), "a": str(b.date()), "giorni_presenti": len(giorni), "feriali_mancanti": buchi[-15:], "n_mancanti": len(buchi)}
        if (oggi - b).days > 4:
            ferme.append(f"{nome}: ultimo dato del {b.date()}")
    return out, ferme


def main() -> int:
    ora = dt.datetime.now(dt.timezone.utc)
    st = json.loads(STATO.read_text()) if STATO.exists() else {"morte_nota": [], "avvisi": {}, "ultimo": {}}
    avvisi: list[str] = []
    prima_volta = not st.get("morte_nota")

    # 1) lavori di accumulo
    for wf, (ore, nome) in ORE_MAX.items():
        d = gh(f"repos/{REPO}/actions/workflows/{wf}/runs?per_page=15")
        if not d:
            continue
        runs = d["workflow_runs"]
        ok = [r for r in runs if r["conclusion"] == "success"]
        in_corso = any(r["status"] in ("in_progress", "queued") for r in runs)
        eta = (ora - dt.datetime.fromisoformat(ok[0]["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600 if ok else 9999
        if eta > ore:
            msg = f"{nome}: ultima esecuzione riuscita {eta:.0f} ore fa"
            if not in_corso and wf in ("accumulo.yml", "dtcc.yml", "daily.yml"):
                r = subprocess.run(["gh", "workflow", "run", wf, "--repo", REPO], capture_output=True, text=True)
                msg += " (fatto ripartire da solo)" if r.returncode == 0 else " (ripartenza automatica non riuscita)"
            avvisi.append(("wf:" + wf, msg))

    # 2) fonti che non hanno dato nulla nell'ultimo giro
    try:
        a = json.loads(Path("data/accumulo_stato.json").read_text())
        for k, v in a.items():
            if isinstance(v, dict) and v.get("richieste", 0) > 0 and v.get("riuscite", 1) == 0:
                avvisi.append((f"fonte:{k}", f"Fonte «{k}»: nell'ultimo giro nessun dato ({v['richieste']} richieste fallite)"))
    except Exception:  # noqa: BLE001
        pass

    # 3) serie ferme
    ferme = []
    for f in SERIE.glob("*.csv"):
        try:
            s = pd.read_csv(f, index_col=0, usecols=[0, 1], parse_dates=True).dropna()
            if len(s) < 10:
                continue
            idx = s.index[-30:]
            gap = max(1.0, float(pd.Series(idx).diff().dt.days.median()))
            eta = (pd.Timestamp(ora.date()) - idx[-1]).days
            if eta > max(3 * gap + 7, 10):
                ferme.append(f.stem)
        except Exception:  # noqa: BLE001
            continue
    ferme_set = set(ferme)
    if prima_volta:
        st["morte_nota"] = sorted(ferme_set)
    nuove = sorted(ferme_set - set(st["morte_nota"]))
    # una serie che riparte esce dall'elenco delle ferme; una nuova ferma viene segnalata una sola volta
    st["morte_nota"] = sorted(set(st["morte_nota"]) & ferme_set | set(nuove))
    if nuove:
        avvisi.append(("serie", f"{len(nuove)} dati hanno smesso di aggiornarsi: " + ", ".join(nuove[:8]) + ("…" if len(nuove) > 8 else "")))

    # 4) dimensione e archivi
    d = gh(f"repos/{REPO}")
    if d and d.get("size", 0) > 3_000_000:
        avvisi.append(("size", f"Il repository pesa {d['size']/1e6:.1f} GB: va alleggerito (limite consigliato 5 GB)"))
    rel = gh(f"repos/{REPO}/releases?per_page=100") or []
    for r in rel:
        if r["tag_name"].startswith("dtcc-raw-") and len(r["assets"]) > 950:   # il vecchio dtcc-raw e' pieno per scelta: i nuovi file vanno nei successivi
            avvisi.append(("rel:" + r["tag_name"], f"Archivio {r['tag_name']} quasi pieno ({len(r['assets'])} file su 1000)"))

    # 5) dati che non si recuperano: fermi da piu' di 4 giorni = perdita in corso
    cop, ferme_irr = copertura()
    Path("data/copertura.json").write_text(json.dumps({"controllo": ora.isoformat(), "fonti": cop}, ensure_ascii=False, indent=1))
    for m in ferme_irr:
        avvisi.append(("irr:" + m.split(":")[0], "DATI CHE NON SI RECUPERANO, fermi: " + m))

    # invio: una volta ogni 24 ore per lo stesso problema
    da_inviare = []
    for k, m in avvisi:
        t = st["avvisi"].get(k)
        if not t or (ora - dt.datetime.fromisoformat(t)).total_seconds() > 86400:
            da_inviare.append(m)
            st["avvisi"][k] = ora.isoformat()
    st["avvisi"] = {k: v for k, v in st["avvisi"].items() if k in {x for x, _ in avvisi}}
    st["ultimo"] = {"controllo": ora.isoformat(), "problemi": [m for _, m in avvisi], "serie_ferme_note": len(st["morte_nota"])}
    STATO.write_text(json.dumps(st, ensure_ascii=False, indent=1))
    print("Problemi:", [m for _, m in avvisi] or "nessuno", "| serie ferme note:", len(st["morte_nota"]))
    if da_inviare:
        from armor import alerts
        alerts.send([{"title": "Accumulo dati: attenzione", "message": "\n".join(da_inviare), "priority": 4, "tags": ["warning"]}])
    hb = os.environ.get("HEARTBEAT_URL", "").strip()
    if hb:   # controllo esterno a GitHub: se questo segnale smette di arrivare, il servizio esterno avvisa
        try:
            import requests
            requests.get(hb, timeout=15)
        except Exception:  # noqa: BLE001
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
