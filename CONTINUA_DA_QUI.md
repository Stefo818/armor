# CONTINUA_DA_QUI — stato del progetto Armor

Ultimo aggiornamento: 2026-11-07 (patch 18: FASI 2, 3 e 4 (4.1, 4.3, 4.4) fatte. Modello in uso: ancora A1).

## Cosa c'è
App PWA su GitHub Pages (https://stefo818.github.io/armor/), repo Stefo818/armor. Workflow: Aggiornamento giornaliero (23:30 UTC, lun-ven), Notizie e analisi, Sito Armor (ogni 15 min), Convalida mensile, Allarmi personali, Agenda del mattino.
Pagine: Oggi, Indici, Valutazioni, Economia e Fed, Grafici, Previsioni, Contesto, Il mio VWCE, Storico, Allarmi + finestra «Assistente Armor» in basso.
Modello in uso: A1 (logistica su 8 variabili di prezzo S&P dal 1928). Indice Armor 1–100 (8 famiglie, AUC 0,72 per calo ≥10% a 3 mesi).

## FASE 0 (fatta in patch 15)
- 0.1 `sources.fetch_fred`: usa l'API ufficiale se esiste il segreto `FRED_API_KEY` (passato solo dal workflow giornaliero), altrimenti CSV pubblico; scarica solo gli ultimi ~14 mesi se la serie esiste già. `parse_fred_json`, `parse_fred_csv`.
- 0.2 Riserva se Yahoo fallisce: Stooq per `sp500` e `nasdaq100`, FRED `VIXCLS` per `vix` (`fallback_source`, `parse_stooq_csv`). Lo stato in `status.json` dice «fonte di riserva».
- 0.3 `salute.py`: tabella «Salute dei dati» in Storico + riga nel bilancio serale se una serie chiave è ferma.
- 0.4 Registro: salva anche tutte le soglie di calo/rialzo per ogni orizzonte (`dn_<hz>_<thr>`, `up_<hz>_<thr>`), scenari a 3 mesi (`scen3m_0..4`), versione modello, Indice Armor e famiglie; `registry.check()` stampa `[registro] colonne mancanti` nel log.
- Test: 24 passano (Python 3.13) e `compileall` ok con 3.11.

## FASE 1 — compiti 1.1 e 1.3 (patch 16)
- `src/armor/fhs.py`: motore FHS senza librerie esterne (numpy + scipy). GJR-GARCH(1,1) con errori t stimato per massima verosimiglianza (varianza con `scipy.signal.lfilter`), simulazione bootstrap di 5.000 percorsi a 126 sedute, `forecast(p, date, sims, vix, w)` con la stessa struttura di `outlook.probability_matrix` (+ `scen`, `_params`, `_sigma_annual`). `backtest_preds` = walk-forward (parametri rifatti ogni 252 sedute con dati fino a data−5). Opzione VIX: varianza del primo giorno spostata verso 0,8·VIX²/252 con peso w (nel confronto: w=0,5, «FHS+VIX»).
- `src/armor/modeleval.py` + comando `python -m armor valuta-modelli [passo]` (default 5 sedute, dal 1990): stessa regola per tutti; frequenza «normale» con soli esiti maturati (purged); A1 con fit solo su esiti maturati (purge incorporato); metriche Brier, BSS (intervallo 90% con bootstrap a blocchi di 63 sedute), log loss, AUC, taratura a 10 gruppi, BSS 1990-2012 e 2013-26. Salva `data/model_eval.json` (e `data/fhs_eval.csv` nel workflow). Passo mensile aggiunto a `valida.yml` (continue-on-error). Tempo: ~1 minuto.
- Il modello in uso resta A1 (nessun cambio, come richiesto).
- Test: 26 passano; nuovi: stima/simulazione/monotonia/no-futuro FHS, purged_base, AUC, bootstrap a blocchi.

### Risultati (1990–2026, date ogni 5 sedute, 1.830–1.855 date per bersaglio; BSS = 1 − Brier/Brier del normale; intervallo 90%)
| Bersaglio | A1 Brier | A1 BSS | A1 AUC | FHS Brier | FHS BSS [90%] | FHS AUC | BSS 2013-26 (A1 / FHS) |
|---|---|---|---|---|---|---|---|
| calo 10g ≥5% | 0,0439 | +0,055 | 0,736 | 0,0431 | +0,073 [+0,01,+0,13] | 0,760 | +0,021 / +0,006 |
| calo 1m ≥5% | 0,1336 | +0,047 | 0,680 | 0,1306 | +0,069 [+0,03,+0,11] | 0,689 | +0,025 / +0,031 |
| calo 1m ≥10% | 0,0376 | +0,061 | 0,764 | 0,0364 | +0,091 [+0,01,+0,19] | 0,797 | +0,040 / +0,046 |
| calo 3m ≥10% | 0,1141 | +0,038 | 0,673 | 0,1107 | +0,067 [+0,01,+0,14] | 0,711 | −0,033 / +0,017 |
| calo 3m ≥15% | 0,0576 | +0,024 | 0,696 | 0,0557 | +0,056 [−0,02,+0,14] | 0,702 | −0,008 / −0,031 |
| calo 6m ≥10% | 0,1716 | +0,039 | 0,638 | 0,1690 | +0,053 [+0,01,+0,12] | 0,673 | −0,077 / −0,010 |
| calo 6m ≥20% | 0,0578 | +0,062 | 0,745 | 0,0560 | +0,091 [+0,01,+0,21] | 0,720 | −0,007 / +0,015 |
| rialzo 10g ≥5% | — | — | — | 0,0326 | +0,163 [+0,12,+0,20] | 0,892 | — / +0,158 |
| rialzo 1m ≥5% | — | — | — | 0,1226 | +0,161 [+0,12,+0,20] | 0,779 | — / +0,195 |
| rialzo 3m ≥10% | — | — | — | 0,1182 | +0,147 [+0,09,+0,21] | 0,756 | — / +0,202 |
| rialzo 6m ≥10% | — | — | — | 0,2304 | +0,052 [+0,01,+0,09] | 0,635 | — / +0,070 |
| rialzo 6m ≥20% | — | — | — | 0,0592 | +0,144 [+0,03,+0,24] | 0,799 | — / +0,321 |
Lettura onesta: FHS batte A1 in Brier su tutti i cali (differenze piccole a 10g/1m, più nette a 3–6 mesi), AUC migliore quasi ovunque, e a 3–6 mesi non è mai nettamente peggio del normale (A1 sì dal 2013). I rialzi grandi sono molto più prevedibili dei cali perché dipendono soprattutto dalla volatilità. Il guadagno dal 2013 è più modesto: FHS misura la volatilità, non la direzione. Attenzione: «rialzo ≥X%» e «calo ≥X%» salgono entrambi quando la volatilità è alta (il modello non dice quale dei due prevarrà).
Taratura FHS (10 gruppi): buona al centro, leggermente troppo prudente a rischio basso e troppo ottimista agli estremi alti (es. calo 3m ≥10%: gruppo più alto previsto 0,34 → reale 0,26): serve la taratura isotonica prevista in 1.4.
Con il passo 21 (più veloce) i numeri sono molto simili.

## FASE 1 — compiti 1.2, 1.4, 1.5, 1.6 (patch 17)
**Esito della regola di adozione: NON superata. Il modello in uso resta A1.** Tentativo registrato in `data/models.json` (chiave `tentativi`, id `E1-combinato`) a ogni Convalida mensile.
- 1.2 `src/armor/model_mv.py`: modello multi-variabile dal 1990 (8 variabili sui prezzi + VIX, variazione VIX a 1 mese, VIX meno volatilità reale, spread BAA e sua variazione, curva 10Y-3M, NFCI; ritardi di pubblicazione rispettati, test no-lookahead). Due algoritmi: logistica e alberi (`monotonic_cst` dove il segno è ovvio). Non inclusi per storia troppo corta: VIX3M/VIX (dal 2006), spread HY (dal 2023), ampiezza, punteggi dell'Indice Armor.
- 1.4 `src/armor/ensemble.py`: pesi ≥0 per orizzonte (log loss fuori campione), taratura isotonica per bersaglio, ritorno al normale `w = clip(BSS 5 anni / 0,10, 0, 1)`, monotonia tra soglie. Tutto walk-forward (solo esiti maturati). Regola di adozione implementata in `ensemble.adoption` (bersaglio principale di ogni orizzonte: BSS meglio di A1 su ≥2 orizzonti sia 2000-12 sia 2013-26 e nessun peggioramento oltre 0,01).
- 1.5 intervalli all'80%: `ensemble.interval_scale/coverage` (fattore k conformale walk-forward). Copertura misurata (obiettivo 80% ± 3): FHS 81–83% a tutti gli orizzonti; A1 (quello mostrato nell'app) 81% a 10g e 1m ma **85% a 3m e 89% a 6m** (intervalli troppo larghi): l'app ora li stringe con k = 0,86 e 0,80 (copertura 80,5% e 80,1%) e scrive sotto «Verifica: in passato questo intervallo ha contenuto il risultato nel X% dei casi». Funzione `spiega.ret_display`, dati letti da `data/model_eval.json` (chiave `intervalli`). Gli scenari restano quelli di A1 (il combinato non è stato adottato).
- 1.6 `src/armor/spiega.py`: «Perché?» ora mostra le prime 3 cause per modello logistico (prima 2), una riga sul motore FHS («Volatilità attesa X% annua contro un normale di Y%») e, in `model_eval.json`, l'importanza per permutazione del modello ad alberi (3m: curva 10Y-3M, NFCI, media 50/200 giorni).
- Test: 31 passano (nuovi: no-lookahead variabili esterne, pesi/monotonia, ritorno al normale con modelli-rumore, intervalli conformali, intervallo dal vivo).
- Tempo di `valuta-modelli`: circa 2 minuti (workflow Convalida mensile, limite 45).

**Tabella finale — bersagli principali dei cali (date dal 1996 al 2026, stesse per tutti i modelli)**

| Bersaglio | Modello | Brier | BSS | AUC | BSS 2000-12 | BSS 2013-26 |
|---|---|---|---|---|---|---|
| calo 10g ≥5% | A1 | 0.0491 | +0.049 | 0.720 | +0.077 | +0.021 |
| calo 10g ≥5% | FHS | 0.0481 | +0.067 | 0.744 | +0.128 | +0.006 |
| calo 10g ≥5% | Combinato | 0.0515 | +0.001 | 0.640 | +0.005 | +0.002 |
| calo 10g ≥5% | Combinato-B | 0.0490 | +0.050 | 0.677 | +0.092 | +0.003 |
| calo 1m ≥10% | A1 | 0.0431 | +0.055 | 0.756 | +0.062 | +0.040 |
| calo 1m ≥10% | FHS | 0.0417 | +0.086 | 0.784 | +0.117 | +0.046 |
| calo 1m ≥10% | Combinato | 0.0473 | -0.038 | 0.651 | -0.067 | +0.021 |
| calo 1m ≥10% | Combinato-B | 0.0426 | +0.065 | 0.691 | +0.091 | +0.031 |
| calo 3m ≥10% | A1 | 0.1267 | +0.027 | 0.657 | +0.052 | -0.033 |
| calo 3m ≥10% | FHS | 0.1232 | +0.054 | 0.687 | +0.083 | +0.017 |
| calo 3m ≥10% | Combinato | 0.1317 | -0.011 | 0.404 | -0.006 | +0.004 |
| calo 3m ≥10% | Combinato-B | 0.1279 | +0.018 | 0.575 | +0.034 | +0.005 |
| calo 6m ≥10% | A1 | 0.1902 | +0.018 | 0.616 | +0.077 | -0.077 |
| calo 6m ≥10% | FHS | 0.1891 | +0.024 | 0.638 | +0.052 | -0.010 |
| calo 6m ≥10% | Combinato | 0.2120 | -0.094 | 0.352 | -0.124 | -0.000 |
| calo 6m ≥10% | Combinato-B | 0.1937 | +0.000 | 0.488 | +0.022 | +0.000 |

**Rialzi (A1 non li calcola)**

| Bersaglio | Modello | Brier | BSS | AUC | BSS 2000-12 | BSS 2013-26 |
|---|---|---|---|---|---|---|
| rialzo 10g ≥5% | FHS | 0.0311 | +0.180 | 0.918 | +0.199 | +0.158 |
| rialzo 10g ≥5% | Combinato | 0.0342 | +0.097 | 0.859 | +0.097 | +0.077 |
| rialzo 10g ≥5% | Combinato-B | 0.0324 | +0.146 | 0.897 | +0.173 | +0.099 |
| rialzo 1m ≥5% | FHS | 0.1217 | +0.167 | 0.785 | +0.157 | +0.195 |
| rialzo 1m ≥5% | Combinato | 0.1265 | +0.135 | 0.762 | +0.107 | +0.186 |
| rialzo 1m ≥5% | Combinato-B | 0.1232 | +0.157 | 0.780 | +0.144 | +0.195 |
| rialzo 3m ≥10% | FHS | 0.1153 | +0.156 | 0.762 | +0.102 | +0.202 |
| rialzo 3m ≥10% | Combinato | 0.1298 | +0.050 | 0.673 | -0.111 | +0.174 |
| rialzo 3m ≥10% | Combinato-B | 0.1214 | +0.111 | 0.732 | +0.023 | +0.201 |
| rialzo 6m ≥10% | FHS | 0.2308 | +0.050 | 0.630 | +0.047 | +0.070 |
| rialzo 6m ≥10% | Combinato | 0.2521 | -0.038 | 0.515 | -0.050 | +0.053 |
| rialzo 6m ≥10% | Combinato-B | 0.2407 | +0.009 | 0.552 | -0.016 | +0.049 |

**Modelli singoli (date dal 1995): multi-variabile contro A1 e FHS**

| Bersaglio | Modello | Brier | BSS | AUC | BSS 2000-12 | BSS 2013-26 |
|---|---|---|---|---|---|---|
| calo 10g ≥5% | A1 | 0.0466 | +0.052 | 0.723 | +0.077 | +0.021 |
| calo 10g ≥5% | FHS | 0.0458 | +0.070 | 0.749 | +0.128 | +0.006 |
| calo 10g ≥5% | MV-logit | 0.0480 | +0.024 | 0.750 | +0.038 | +0.024 |
| calo 10g ≥5% | MV-GBM | 0.0478 | +0.029 | 0.732 | +0.057 | +0.001 |
| calo 1m ≥10% | A1 | 0.0417 | +0.057 | 0.761 | +0.062 | +0.040 |
| calo 1m ≥10% | FHS | 0.0403 | +0.088 | 0.791 | +0.117 | +0.046 |
| calo 1m ≥10% | MV-logit | 0.0445 | -0.007 | 0.689 | -0.036 | +0.039 |
| calo 1m ≥10% | MV-GBM | 0.0445 | -0.007 | 0.691 | -0.011 | -0.004 |
| calo 3m ≥10% | A1 | 0.1221 | +0.032 | 0.668 | +0.052 | -0.033 |
| calo 3m ≥10% | FHS | 0.1185 | +0.060 | 0.701 | +0.083 | +0.017 |
| calo 3m ≥10% | MV-logit | 0.1466 | -0.163 | 0.538 | -0.100 | -0.115 |
| calo 3m ≥10% | MV-GBM | 0.1416 | -0.123 | 0.580 | -0.063 | -0.106 |
| calo 6m ≥10% | A1 | 0.1824 | +0.028 | 0.633 | +0.077 | -0.077 |
| calo 6m ≥10% | FHS | 0.1807 | +0.037 | 0.659 | +0.052 | -0.010 |
| calo 6m ≥10% | MV-logit | 0.2541 | -0.354 | 0.436 | -0.421 | -0.209 |
| calo 6m ≥10% | MV-GBM | 0.2267 | -0.208 | 0.561 | -0.109 | -0.251 |

### Lettura onesta
- Il combinato con la ricetta fissata in anticipo è PEGGIORE di A1 su tutti gli orizzonti nel 2000-12 e dà BSS negativo a 1m, 3m e 6m (6m: −0,094). Criterio di accettazione del piano (BSS ≥0 a 3 e 6 mesi) non soddisfatto.
- Cause viste nei dati: (1) la taratura isotonica si adatta troppo ai pochi casi indipendenti (le finestre si sovrappongono): da sola trasforma un +0,04 in −0,06; (2) il ritorno al normale basato sull'abilità degli ultimi 5 anni reagisce in ritardo; (3) i modelli multi-variabile sono PEGGIORI di A1 a 1m, 3m e 6m (BSS fino a −0,35): più variabili = più adattamento al rumore. La media semplice dei motori (senza taratura) è circa FHS.
- «Combinato-B» (senza taratura isotonica) è stato provato DOPO aver visto i risultati: non è adottabile (non supera comunque la regola: peggiora 10g, 3m, 6m oltre 0,01) ed è nel file solo per informazione.
- FHS da solo batte A1 nel BSS su 10g, 1m, 3m, 6m (primari) ma il piano chiede di adottare solo il combinato; FHS non è stato adottato. Domanda aperta per l'utente/Opus: nella Fase 2 o 4 valutare FHS come motore, mettendolo in «modalità ombra» (Fase 4.1) per raccogliere esiti veri prima di sostituire A1.

## Da fare dall'utente (una volta)
1. Creare la chiave su https://fred.stlouisfed.org/docs/api/api_key.html
2. GitHub → repo armor → Settings → Secrets and variables → Actions → New repository secret: `FRED_API_KEY`.

## FASI 2, 3, 4 (patch 18)
**FASE 2 — Indice Armor** (`armor_index.py`, `learning.py`, `model_mv.py`)
- 2.1 `iso_probs`: regressione isotonica (indice del giorno → evento dopo), solo esiti noti. Frase in «Oggi» e in Indici: «Con un indice a X, in passato un calo ≥10% entro 3 mesi è arrivato nel Y% dei casi (normale Z%)». Oggi: indice 50 → calo 10% a 3 mesi 16% (normale 17%).
- 2.2 `check_weights` (comando `valuta-modelli`, al massimo 1 volta l'anno, scrive `data/armor_weights.json`): pesi stimati (logistica con coefficienti ≥0, fit fino a set 2012, prova dal 2013). **Non adottati**: AUC dal 2013 peggiore o uguale su tutti e 3 gli eventi (−0,018, −0,007, +0,002). Restano i pesi fissi 22/18/8/12/12/8/6/14. `combine()` usa `weights_in_use()`.
- 2.3 le famiglie dell'Indice (6 con storia lunga; escluse «Sentimento e ampiezza» per storia corta e «Modello statistico» perché circolare), spostate del ritardo di pubblicazione (30 sedute per mensili, 5 credito, 1 le altre), entrano nel modello multi-variabile (`MVEngine(fam=True)`, modelli `MVF-logit`, `MVF-GBM`, set «famiglie» in `model_eval.json`). **Non migliorano**: a 3 e 6 mesi restano peggiori di A1 (BSS 3m −0,11/−0,05, 6m −0,32/−0,18 contro A1 +0,02/+0,01). Sono solo in ombra.
- 2.4 `learning.index_live_auc`: AUC dal vivo dell'Indice (registro giornaliero), mostrata in Storico solo con ≥40 esiti con evento (ora «in raccolta»), più tabella per fascia.
**FASE 3 — App** (`ui.py`, `report.py`, `parts.py`, `sitedata.py`, `alerts.py`)
- 3.1 «Oggi» = 5 blocchi (Cosa faccio, Indice+probabilità, Calo/Rialzo con «Perché?», P/E e P/S, Prossimo evento). Il vecchio giudizio con semafori, rischi e opportunità è in cima alla pagina Indici; i prezzi live nella pagina «Il mio VWCE e PAC».
- 3.2 pagina «Quanto fidarsi»: grafico di taratura (10 gruppi) per ogni orizzonte da `model_eval.json` (set «modelli», modello A1), BSS con intervallo, copertura intervalli, frase onesta (`ui.verdict`: «batte» solo se l'intervallo al 90% è tutto sopra 0). Oggi: nessun orizzonte batte il normale con certezza; a 3 e 6 mesi dal 2013 A1 è peggio del normale.
- 3.3 velocità: `site/series/<chiave>.json` (una serie per file, caricata solo all'apertura del grafico), `data.json` ridotto a indice (2 KB); in `index.html` c'è solo «Oggi» (59 KB, 17 KB compressi) e le altre pagine e l'Assistente si caricano da `site/pages/*.html` alla prima apertura (`build(..., lazy=True)`; il file locale `Armor_dashboard.html` resta tutto in una pagina). Service worker v7.
- 3.4 notifiche (`alerts.py`): solo cambiamenti (fascia Indice Armor, divergenza attivata, evento importante oggi/domani, previsione a 1 mese da basso/normale a elevato/alto, VWCE ±3%); massimo 1 al giorno (`pick_daily`, altrimenti elenca gli altri cambiamenti nel testo); rapporti settimanale/mensile in coda a priorità bassa (partono solo se non c'è altro); niente più bilancio serale né agenda del mattino (solo se c'è un evento importante). Gli allarmi personali sono fuori dal limite.
- 3.5 «Il mio PAC» (pagina «Il mio VWCE e PAC»): importo e data di inizio in localStorage del telefono (chiave `armor_pac_v1`), versato, valore stimato, prezzo medio di carico, effetto dei cali (tabella −5/−10/−20%), calo massimo dall'inizio. Nessun consiglio di vendita.
**FASE 4**
- 4.1 modalità ombra (`shadow.py`): ogni giorno FHS, MV-logit, MV-GBM, MVF-GBM e «Combinato (pesi)» scrivono in `data/journal_shadow.csv` (stessa catena di firme, `journal.verify(path)`). Confronto dal vivo in Storico → «Apprendimento»; serve almeno ~6 mesi. Il modello in uso resta A1.
- 4.4 rapporto mensile (`rapporto.py`): generato alla prima esecuzione giornaliera dal 1° del mese (`data/reports/mensile-AAAA-MM.json`), in Storico e nell'Assistente; comando `python -m armor rapporto-mensile`.
- 4.3 FinBERT nei modelli (`news_signal.py`): pronto e SPENTO (`ATTIVO = False`, servono ≥548 giorni di `news_sent_macro` nel registro e la regola di adozione). Per accenderlo: `ATTIVO = True` e collegare `model_mv.news_extra` in `MVEngine`. Prima data utile = prima riga del registro con tono + 18 mesi.
- Test: 39 passano. Verifica UI con Playwright a 430 px: tutte le pagine si caricano a richiesta, nessun errore in console, PAC (calcolo e persistenza dopo ricarica), grafico a finestra, Assistente e calendario funzionanti.

## PATCH 19 — Mappa settimanale e calendario interattivo (`mappa.py`)
- **Mappa settimanale dei segnali** (sostituisce la mappa mensile): una colonna per settimana, fino a 10 anni (pulsanti 1/3/5/10 anni). Righe: VWCE e S&P 500 (rendimento % della settimana, in cima), Indice Armor, 8 famiglie (con ▸ per aprire i singoli indicatori) e tutti gli indicatori (VIX, VVIX, SKEW, MOVE, curva VIX, spread, curve dei tassi, valutazioni, tendenza, AAII, ampiezza, dollaro, Sahm, sussidi, probabilità del modello, EPU). Put/Call: solo 1 giorno di storia nell'archivio, la riga compare da sola quando ci sono ≥60 giorni (`semafori._arch_series`, per ora non incluso).
- Click o mouse su un quadratino: finestra con valore reale, punteggio e colore, cosa misura, quando preoccupa, perché quel colore (zone), variazione sulla settimana prima, famiglia e peso; per l'Indice: cosa lo spinge in alto/basso; per le famiglie: indicatori che la compongono; per i rendimenti: VIX d'inizio settimana e oscillazione attesa. Tocco sul nome di una riga: scala «a che valori corrispondono i colori» (mediana dei valori reali per i punteggi 10/30/50/70/90 negli ultimi ~10 anni). Statistica descrittiva (non previsione): S&P 500 nelle 4 settimane dopo per fascia verde/rossa.
- Dati in `site/series/mappa.json` (~200 KB, 68 KB compressi) caricati solo quando la mappa è visibile. Nel file locale `Armor_dashboard.html` sono incorporati. In «Oggi» (in fondo) c'è la versione compatta (1 anno), caricata da `pages/mappa.html` con `data-lazybox` (IntersectionObserver in `parts.LAZY_CORE`); in «Indici» la versione completa.
- **Calendario**: tre viste (Giorni, Settimane, Mesi) in `site/series/cal.json` (~57 KB). Per ogni giorno/settimana/mese: previsto (tendenza storica media ± oscillazione da VIX della sera prima: giorno VIX/15,87, settimana VIX/7,1, mese VIX/3,46; per il VWCE la stessa oscillazione × rapporto di volatilità storico VWCE/S&P), reale, scostamento in punti e in σ, Indice Armor a inizio e fine periodo, probabilità di calo di Armor a inizio periodo (p_10g per settimana, p_1m per mese da `risk_history.csv`) e peggior calo realmente avvenuto. Giorni futuri: solo oscillazione attesa. Tocco su giorno/riga = dettaglio.
- Limiti dichiarati nell'app: Armor non prevede la direzione di un singolo giorno; «previsto» è la tendenza storica + oscillazione, non un modello direzionale. VWCE prima di lug 2019 = proxy VT/EURUSD.
- Servizio: service worker v8. Test: 40 passano.

## Prossimo passo
1. Controllare dopo 2-3 giorni che `data/journal_shadow.csv` cresca e che il giornaliero resti sotto i 15 minuti.
2. FASE 4.2 (taratura dal vivo) quando ci sono ≥250 previsioni scadute; confronto in ombra dopo ~6 mesi (decidere su FHS).
3. Nuova Convalida mensile: rifà `model_eval.json`, pesi (solo se è passato un anno) e prova del combinato.

## PATCH 20
- `bande.py`: fascia attesa calibrata (10°/50°/90° percentile di rendimento/(VIX/√h), solo dati noti prima di ogni anno) al posto di «±VIX/√h». Copertura 77-79% (vecchia 89-93%), fasce più strette 28-35%. Valutazione in `data/bande_eval.json`.
- Direzione su/giù: nessun indicatore testato batte la frequenza storica (BSS ≤ 0, AUC ≤ 0,5). L'app mostra fascia + frequenza storica di rialzo, non una freccia di direzione.
- `cruscotto.py`: frecce ieri / settimana fa per Indice Armor, VIX, Put/Call (archivio put/call ancora corto: «in raccolta»), termometro VIX, finestra con 3 indici (settimana/mese/3 mesi), ticker Assistente con VWCE live.
- `confronto.py`: grafico combinato giornaliero dal 2000 (S&P e VWCE tratteggiati base 100 + serie attivabili: Indice Armor, probabilità calo/rialzo, VIX, spread HY, famiglie).
- Indicatori credito (ANFCI, SLOOS, Credit-to-GDP gap, HY, BAA10Y): monitorati; entrano nell'Indice solo se il test mensile (`valuta-modelli`) li promuove (AUC +0,01 in ≥2 eventi su 3). Revisioni utili: nessuna fonte gratuita affidabile, non implementato.
- `holdings.py`: capitalizzazione in $ mld per titolo, aggiornata nel ciclo giornaliero.
- Confronto con QMRFS in Fiducia (`data/confronto_qmrfs.json`): A1 NON migliore di QMRFS; FHS (ombra) leggermente meglio ma non certo.
- sw.js cache v9.
- Da fare: lanciare `valuta-modelli` dopo che il giornaliero ha scaricato le serie FRED nuove; confrontare i motori in ombra tra ~6 mesi; aggiungere feature da opzioni (put premium) come QMRFS.

## PIANO MODELLO (dopo la patch 20)
Il piano completo per migliorare le previsioni è in `PIANO_MODELLO.md`: dati sulla salute delle aziende, storia lunga, modello a due stadi, analoghi, regole anti-illusione e regole di adozione, fasi delle patch 21-23. Script dell'analisi di partenza: `scratch/ricerca_opus/`. Copia del progetto nel cloud: `scripts/copia_cloud.py`.

## PATCH 21 (Fase A del PIANO_MODELLO: dati nuovi)
- `sources.py`: Yahoo `iwm, smh, iyt, kre, copper` (HG=F); `fetch_shiller()` restituisce anche prezzo, dividendi, utili, CPI e GS10 dal 1871.
- `fondamentali.py` (nuovo):
  - `FRED_NUOVE`: CP, DRBLACBS, CORBLACBS, DRCCLACBS, BUSLOANS, CPILFESL, PCEPILFE, T5YIFR, CFNAI, SAHMREALTIME, CCSA, PERMIT, ISRATIO, USREC, RECPROUSM156N, M2SL, NFCICREDIT/LEVERAGE/RISK, KCFSI, BAA, AAA, GS10, TB3MS, CPIAUCNS.
  - BCE CISS (giornaliero), FINRA margin debt (pagina + Excel, un tentativo), Shiller.
  - Le lente si riscaricano ogni 6 giorni (`data/fonti_lente.json`), con un tempo massimo di 200 s; se FRED fallisce 2 volte di fila si salta il resto.
  - `raccogli_revisioni()`: 30 titoli, Yahoo `eps_revisions` + `earnings_estimate`, pesati per capitalizzazione, in `rev_breadth` e `fwd_growth` (storico da oggi), dettaglio in `data/revisioni_oggi.json`.
  - `calcola()`/`aggiorna_derivate()`: eps_sp, eps_g12/g3, sales_g12, margin_sp, erp, cp_g4, cp_gdp, busloans_g6, cpi/core/core_pce yoy, infl_acc, real_ff, net_liq (miliardi) e net_liq_13w, m2_yoy, claims_up, ccsa_yoy, permit_yoy, margin_yoy, indpro_g12, sahm, curve_lunga, baa_lungo, forza relativa a 3 mesi (rel_small/eqw/cicl/semi/trasp/banche/rame_oro/credito/emergenti).
  - `LAG` (giorni dopo la data del dato) + `nota_al()` + `mensile()` (valore noto a fine mese).
- Ritardo degli utili: 150 giorni. Prova di sensibilità (calo ≥10% entro 6 mesi, 2000-2018, solo utili): con 60 giorni AUC 0,75, con 120 giorni 0,66, con 180 giorni 0,63. Gli utili mensili storici sono interpolati tra trimestri e pubblicati dopo, quindi con ritardi brevi c'era sguardo al futuro. Da ricordare in Fase B.
- `jobs.py`:
  - `fonti_nuove()` dentro `tutto` (fonti lente 240 s, revisioni 90 s); derivate sempre;
  - `dati-completi` forza le lente;
  - nuovo comando `ricerca`;
  - `valuta-modelli` prova anche i nuovi candidati.
- `semafori.py`:
  - 33 voci nuove nei gruppi «Salute delle aziende», «Inflazione», «Liquidità e leva», «Mercato interno», più CFNAI, sussidi e permessi in «Economia»;
  - insieme `MONITORATI` con etichetta «monitorato · non nell'Indice» e nota nei gruppi nuovi.
- `armor_index.py`: `NEW_IND_FOND` (21 candidati, ognuno nella sua famiglia) + `_new_items()`; `test_new_indicators` e `_apply_extra` generalizzati, stessa regola (AUC +0,01 in ≥2 eventi su 3, nessuno sotto -0,01). Prova locale: nessun candidato adottato (variazioni sotto 0,01).
- `salute.py`: 9 serie nuove nella salute dei dati.
- `ricerca.py` (nuovo) + workflow `ricerca.yml` (manuale e il 3 di ogni mese, salva `data/ricerca`):
  - dataset mensile con ritardi, obiettivi (calo10 3/6/12, calo20 12, rialzo 1/3/6/12);
  - `walk_forward` con purge, che non accetta esiti dopo il 31/12/2018 senza `holdout=True`;
  - `segnali_singoli` (soglie pre-registrate), `conteggio_segnali`, logistica per famiglia, storia lunga, `episodi`, `analoghi` (non validati);
  - registro in `data/ricerca/registro_prove.csv`.
- Prova locale con i soli dati già presenti (mancano ancora le serie nuove), 1960-2018:
  - «Solo prezzi», calo ≥10% entro 6 mesi: AUC 0,64, BSS +0,07;
  - «Storia lunga»: AUC 0,63, BSS +0,06;
  - famiglia Salute delle aziende (utili, ritardo 150 gg), 2000-2018: AUC 0,65, BSS -0,02;
  - direzione: nessun miglioramento.
- Test: 48 verdi (6 nuovi, senza rete).
- Prossimo: l'utente salva, lancia «Aggiornamento giornaliero Armor» (scarica le serie nuove) e poi `git pull`. Poi Fase B (prompt 2 del piano).

## PATCH 22 + 23 (Fase B, Fase C, prova finale) + sezione «Aziende VWCE»
**Dati arrivati**: 33 serie nuove su 34 (giornaliero dell'8/11 dopo la patch 21). Non è arrivato solo il margin debt FINRA (pagina 404): ora si provano due indirizzi (`FINRA_PAGES`). Revisioni degli utili: 30 titoli, ampiezza +23, crescita attesa +21,7%.

**Errori corretti**
- `fondamentali.calcola` si fermava con KeyError 'fedfunds' appena c'era l'inflazione di fondo. Nel giornaliero dell'8/11 nessuna serie derivata era stata aggiornata. Ora usa un defaultdict e `fedfunds` è tra gli input.
- Il registro delle prove mescolava colonne diverse: ora ha colonne fisse (`COLONNE_REG`).

**Fase B** (`ricerca.fase_b`, regole pre-registrate in testa alla sezione Fase B di `ricerca.py`)
- Modelli provati, su 8 obiettivi × 2 periodi:
  - logistica;
  - alberi monotoni con taratura di Platt (mai con pendenza negativa);
  - mesi simili (k=25);
  - famiglie combinate con pesi non negativi;
  - due stadi (recessione entro 12 mesi da USREC/NBER, purge 24 mesi, poi calo);
  - «caro + deterioramento»;
  - conteggio dei segnali.
- Riferimenti sugli stessi mesi: Solo prezzi, Indice Armor (valore grezzo), A1 (`risk_history.csv`).
- Registro: 256 combinazioni uniche (96 Fase A, 148 Fase B, 12 prova finale).

**Risultati, AUC su 100 e BSS**

1960-2018, riferimento «Solo prezzi»:

| Obiettivo | Esito |
|---|---|
| Calo ≥10% entro 3 mesi | Due stadi 71 (BSS +0,09), Famiglie 70 (+0,04), riferimento 65. **Entrambi promossi in ombra.** |
| Calo ≥10% entro 6 mesi | Migliore 64 (Famiglie), riferimento 64. Nessuno promosso. |
| Calo ≥10% entro 12 mesi | Migliore 62, riferimento 61. Nessuno promosso. |
| Calo ≥20% entro 12 mesi | Migliore 62, riferimento 66. Nessuno promosso. |

Sottoperiodi dei promossi (1960-89 / 1990-2009 / 2010-18), contro il riferimento:
- Due stadi: 67 / 82 / 49 contro 62 / 75 / 40.
- Famiglie: 66 / 78 / 62 contro 63 / 75 / 40.

2000-2018, riferimento Indice Armor (A1 a 3 mesi 74):

| Obiettivo | Migliore | Indice Armor |
|---|---|---|
| Calo ≥10% entro 3 mesi | 72 (Conteggio) | 78 |
| Calo ≥10% entro 6 mesi | 65 (Mesi simili) | 77 |
| Calo ≥10% entro 12 mesi | 68 (Due stadi) | 71 |
| Calo ≥20% entro 12 mesi | 95 (Mesi simili) | 92 |

Il 95 dei mesi simili è migliore in un solo sottoperiodo, quindi non promosso. Nessuno promosso nel 2000-2018.

Direzione: nessun modello con BSS > 0,01 su nessun orizzonte. **Resta imprevedibile.**

I mesi simili non hanno superato la regola, quindi `analoghi_validati` = falso: nell'app sono etichettati «descrittivo, non è una previsione».

Episodi 1960-2018 (Famiglie, calo ≥10% entro 12 mesi), mesi in allarme nei 12 mesi prima del massimo:

| 1966 | 1968 | 1973 | 1980 | 1987 | 2000 | 2007 |
|---|---|---|---|---|---|---|
| 12 | 10 | 3 | 7 | 0 | 0 | 5 |

In tutto 159 mesi di allarme, di cui 79 falsi.

**Prova finale 2019-2026** (`ricerca.prova_finale`, UNA volta, salvata in `data/ricerca/prova_finale.json`; se il file esiste non si rifà)

| Obiettivo | Mesi / eventi | Indice Armor | A1 | Solo prezzi | Modelli promossi |
|---|---|---|---|---|---|
| Calo ≥10% entro 3 mesi | 91 / 13 | 60 | 40 | 60 | Famiglie 46 (BSS -0,09); Due stadi 52 (BSS -0,07) |
| Calo ≥10% entro 6 mesi | 88 / 22 | 46 | 34 | 53 | — |
| Calo ≥10% entro 12 mesi | 82 / 34 | 31 | — | 43 | — |
| Calo ≥20% entro 12 mesi | 82 / 16 | 21 | — | 25 | — |

- **Adottati: nessuno.** I numeri principali dell'app non cambiano.
- Nel 2019-2026 i grandi cali (2020, 2022, 2025) sono partiti da situazioni calme, e dopo i cali il rischio misurato era alto mentre il mercato risaliva. Per questo anche l'Indice Armor e A1 a 6-12 mesi sono sotto 50.

**Fase C** (`ciclico.py`)
- `aggiorna()` gira ogni giorno in `tutto` e scrive `data/ciclico_oggi.json`:
  - stato dei 13 segnali con i valori noti oggi;
  - percentile del numero di segnali accesi dal 1990;
  - mesi simili;
  - previsioni dei modelli in ombra, anche in `data/ombra_ciclica.csv`.
- Oggi:
  - riquadro «Rischio ciclico 6-12 mesi»: segnali accesi/spenti con le frequenze 1990-2018 da `fase_b.json`; senza percentuale, perché nessun modello è adottato;
  - riquadro «Mesi del passato più simili a oggi», descrittivo.
- Quanto fidarsi: sezione «Ricerca modello» (migliore contro riferimento per obiettivo, prova finale, direzione, episodi).
- Mappa: 8 righe nuove monitorate (utili, sussidi, prestiti in ritardo, inflazione di fondo, CISS, piccole aziende, ciclici, liquidità Fed), con il percentile invertito per quelle in cui «basso = rischio».
- Lettura dell'8/11/2026:
  - 3 segnali accesi su 13 (CAPE > 30, premio utili-bond < 1%, inflazione > 4%), 55° percentile;
  - ombra a 3 mesi: Famiglie 21%, Due stadi 28%, contro una frequenza normale del 15%;
  - mesi simili: 17 su 25 in rialzo a 12 mesi, mediana +8,9%, 10 su 25 con un calo ≥10% lungo la strada.

**Aziende VWCE** (`aziende.py`, nuova pagina «Aziende VWCE»)
- Lista: 47 candidate. Peso stimato dalla capitalizzazione (riferimento `holdings.json`, altrimenti NVIDIA 5%); si tengono le prime 30.
- Bilanci Yahoo:
  - conto economico trimestrale e annuale: fatturato, utile netto, utile operativo → margine operativo;
  - stato patrimoniale: debito totale, liquidità.
- Confronto: ultimo trimestre contro lo stesso trimestre dell'anno prima (se ci sono almeno 5 trimestri), altrimenti anno fiscale contro il precedente.
- Etichetta con regola fissa: fatturato ±3%, utile ±5%, margine ±1 punto, debito netto su fatturato ±0,05. Con +2 punti «In miglioramento», con -2 o meno «In peggioramento».
- Download in `fonti_nuove()` una volta ogni 6 giorni, tempo massimo 240 s, 6 in parallelo. Se un'azienda fallisce si tiene il dato precedente (segnalato); se falliscono tutte si tiene il file precedente.
- Non ancora scaricato: il primo giro avviene nel prossimo giornaliero.

**Altro**
- Comando `ricerca-finale` (mostra il risultato salvato).
- `ricerca.run()` = Fase A + Fase B: il workflow mensile rifà la ricerca ma non la prova finale.
- `sw.js` v10. Test 54 verdi.

**Prossimo**
- Controllare la prima esecuzione di Aziende VWCE (riga `[aziende]` nel log) e del margin debt.
- Tra circa 6 mesi confrontare `ombra_ciclica.csv` con gli esiti reali.
- I modelli promossi in futuro dalla ricerca mensile restano in ombra: per adottarli servirebbe una nuova prova su anni non usati (dopo il 2026).

## PATCH 24 (tasto aggiorna, dati sempre aggiornati, VWCE serale, trimestrali chiare, contratti firmati, motore per orizzonte)
- **Tasto «⟳ Aggiorna dati»** (`forza.py`, in alto a destra su tutte le pagine):
  - avvia via API GitHub `site.yml` (prezzi + pagina, 3-5 min) oppure `daily.yml` (tutto, 20-30 min);
  - segue lo stato ogni 20 s; dopo il giornaliero aspetta anche la ricostruzione del sito e poi ricarica;
  - serve una chiave GitHub «fine-grained» (solo repository armor, permesso Actions: Read and write), salvata solo nel browser del telefono (`localStorage armor_gh_token`);
  - banner «Dati non aggiornati» se una serie chiave è ferma (`salute.compute`, luce rossa).
- **Dati sempre aggiornati**:
  - `site.yml`: nuove esecuzioni alle 22:05 e 22:35 UTC (dopo le 23 italiane, chiusura di Lang & Schwarz); si ricostruisce dopo ogni workflow di dati (giornaliero, notizie, ricerca, convalida, mattino);
  - `daily.yml`: giro di riserva alle 04:40 UTC (mar-sab);
  - bilanci delle aziende riletti ogni giorno (`GIORNI = 1`);
  - `sw.js` v11: le chiamate ad altri siti (API GitHub) non passano mai dalla cache.
- **VWCE serale** (`live.py`):
  - oltre alle 7 sedi Yahoo (Xetra 17:30, Stoccarda/gettex fino alle 22), si provano onvista (`api.onvista.de` snapshot, più sedi con orario, compresa Lang & Schwarz fino alle 23) e Tradegate (`refresh.php`, ora non indicata: usata solo con scambi del giorno, con ora = adesso o le 22:00);
  - vince l'ultimo scambio entro ±3% da Xetra;
  - nel log: riga `[live] VWCE: prezzo da sede alle ora · sedi lette: …`.
  - Le due fonti nuove NON sono verificabili da qui (rete bloccata): controllare la riga `[live]` nel log di «Sito Armor». Se onvista e Tradegate non rispondono, resta l'ultima sede Yahoo (di solito 21:30-22:00).
- **Aziende VWCE**:
  - sempre l'ultima trimestrale con i mesi esatti (es. «lug-set 2026, 3 mesi»); le semestrali (aziende europee) sono indicate come tali;
  - confronto con lo stesso periodo di un anno prima, oppure con il periodo precedente, dichiarato;
  - elenco «Aumentati / Diminuiti»;
  - ultimo anno fiscale separato.
  - Fatturato 12 mesi = somma degli ultimi 4 trimestri (o 2 semestri, o anno fiscale).
  - Nuovi rapporti: capitalizzazione/fatturato 12 mesi e capitalizzazione/(fatturato 12 mesi + contratti già firmati non ancora fatturati, RPO), con anni di fatturato coperti e crescita annua dei contratti.
  - RPO dalla SEC (`data.sec.gov` companyconcept: us-gaap RevenueRemainingPerformanceObligation o ifrs-full TransactionPriceAllocatedToRemainingPerformanceObligations), richieste in fila con User-Agent «Armor personal research armor-bot@users.noreply.github.com» (variabile `SEC_USER_AGENT` per cambiarlo). Dove l'azienda non li pubblica: «non pubblicati».
- **Un motore per ogni orizzonte** (`campioni.py`, `data/campioni.json`, rifatto in `valuta-modelli`):
  - regola: uno sfidante (FHS, FHS+VIX) sostituisce A1 se il BSS è migliore di almeno 0,005 sia nel 2000-2012 sia nel 2013-oggi, l'AUC non è peggiore di oltre 0,01 e le altre soglie non peggiorano; vince il migliore nel sottoperiodo peggiore;
  - esito sulla valutazione del 7/11/2026:

    | Orizzonte | Motore | BSS 2000-12 | BSS 2013-26 | Battuto |
    |---|---|---|---|---|
    | 10 giorni | A1 | — | — | FHS peggiore nel 2013-26 (0,006 contro 0,021) |
    | 1 mese | FHS+VIX | 0,113 | 0,052 | A1: 0,062 / 0,040 |
    | 3 mesi | FHS+VIX | 0,084 | 0,020 | A1: 0,052 / -0,033 |
    | 6 mesi | A1 | — | — | FHS peggiore nel 2000-12 |

  - Coerenza: la probabilità di un calo entro un orizzonte più lungo non può essere più bassa della stessa soglia a un orizzonte più breve (si alza e si annota).
  - Il diario registra `A1+FHSV(1m,3m)`; la modalità ombra riceve sempre le stime di A1 puro.
  - Le schede delle previsioni indicano il motore e la stima di A1.
  - Le parole delle schede non dicono più «tranquillo» quando il rischio è sopra il solito.
  - Esempio dell'8/11: calo ≥10% entro 1 mese 11% (A1 3%), entro 3 mesi 24% (A1 8%), entro 6 mesi alzato a 24% per coerenza.
  - È una scelta fatta guardando la valutazione esistente (un po' di scelta a posteriori): la modalità ombra continua e la regola si rifà ogni mese.
- Test: 58 verdi.

## PATCH 25 (lista dei semafori cliccabile)
- `semafori.lista_html()` crea la finestra `#semmod` con tutti i semafori divisi per colore: a rischio (rosso), attenzione (giallo), tranquilli (verde), solo informativi.
  - Filtri in alto; dentro ogni sezione l'ordine è dal percentile più estremo.
  - Ogni riga mostra nome, famiglia, «monitorato», data del dato, percentile, soglie (per rossi e gialli) e valore.
  - Toccando una riga si apre il grafico; un pulsante porta alle schede complete in Indici.
- Si apre con qualsiasi elemento `data-semlist='all|ba|wa|ok'` (`LISTA_JS`, gestore unico sul documento, funziona anche nell'Assistente caricato dopo).
  - Bilancio del giorno: `bilancio.day_html` rende cliccabili «N rossi, N gialli, N verdi» + «vedi la lista» con `semafori.cliccabile()`, anche sui bilanci già salvati.
  - Oggi: nuova riga «Semafori di oggi» sotto gli indici principali.
  - Indici: i conteggi in cima sono cliccabili.
- Nota: il bilancio del giorno conta i semafori all'ora del giornaliero, la lista mostra i valori al momento della pagina, quindi i numeri possono differire di poco.
- `sw.js` v12. Test 59 verdi.

## PIANO ARMOR 3 (dopo la patch 25)
Il piano successivo è in `PIANO_ARMOR3.md`: sintesi delle revisioni di Claude, GPT, Gemini e DeepSeek più due misure sul codice reale.
- Misure: persistenza del GARCH 0,989 (emivita circa 63 sedute); a 252 sedute centro della distribuzione e probabilità di calo corretti, ma code che esplodono (curtosi 50-75 contro 1-3 storica).
- Fasi: 0 (A1 di nuovo riferimento, FHS+VIX sperimentale affiancato), 1 (verifica rigorosa e protocollo), 2+7 (motore unico di percorsi e diario v3), 3 (VWCE in euro), 4 (affidabilità), 5 (simulatore PAC), 6 (esperimenti VRP/HAR).

## PATCH 26 (Fase 0 del PIANO ARMOR 3: A1 di nuovo numero principale)
- `jobs.forecast()` non sostituisce più le probabilità: A1 è il riferimento ufficiale a tutti gli orizzonti e il diario registra `model=A1`.
- `campioni.sfidante()` calcola FHS+VIX (peso 0,5, VIX dell'ultima seduta entro 7 giorni) e lo salva in `pred[hz]['sfidante']` = `{motore, p, div, vix}`. `campioni.applica()` resta solo per i test.
- Badge «Divergenza» (`campioni.divergenza`): |sfidante − A1| ≥ 5 punti e rapporto ≥ 2 sulla soglia principale. Le schede (`chiaro.horizon_simple`) mostrano «Sperimentale: modello in prova (FHS+VIX) X% (A1: Y%)» e la spiegazione. Nessuna media.
- `campioni.avvisi_coerenza()`: solo avviso se A1 non è monotono tra orizzonti, senza toccare i numeri.
- Diario ombra: FHS+VIX aggiunto accanto a FHS (`shadow.predictions`, nome `FHS+VIX`).
- «Quanto fidarsi»: la sezione si chiama «Sfidanti in prova»; testo: la scelta fu fatta guardando la stessa valutazione, non è una prova; revisione descrittiva il **10 maggio 2027**, nessuna promozione automatica.
- Nuovi download (solo in GitHub Actions): `vix6m` (^VIX6M), `vix1y` (^VIX1Y) con Yahoo; `dexuseu` (FRED DEXUSEU); `sp_open`, `sp_high`, `sp_low` (^GSPC dal 1990, una sola richiesta, `sources.fetch_sp_ohlc`). Se non arrivano il ciclo continua: serviranno a Fase 2 (curva VIX), Fase 3 (euro) e Fase 6a (Yang-Zhang). **Non verificati da qui (rete bloccata): controllare i log di «Aggiornamento giornaliero Armor».**
- `sw.js` v13. Test 60 verdi.

## PATCH 27 (Fase 1 del PIANO ARMOR 3: revisione del codice, verifica.py, protocollo)
### 1a. Rapporto di revisione del codice (nessun errore grave trovato; test in `test_revisione_codice_definizioni_e_purge`)
| Punto | Esito |
|---|---|
| `features.fwd_maxdd` | **Corretto, ma nome fuorviante**: è il calo massimo rispetto al prezzo di OGGI nelle h sedute successive (minimo/prezzo − 1), non il massimo drawdown. Dichiarato nel protocollo; il massimo drawdown vero è un obiettivo separato nel motore di percorsi (Fase 2). |
| «10 giorni» | = 7 sedute (circa 10 giorni di calendario). Corretto e coerente ovunque (`config.HORIZONS`). |
| Purge in `Engine.fit` e `modeleval.purged_base` | **Corretto**: addestramento con le sole righe la cui finestra futura finisce entro la data (data ≤ t − h); base «normale» = esiti maturati. Testato. |
| `modeleval`, `fhs.backtest_preds` | Corretto: parametri rifatti ogni anno con embargo di 5 sedute, varianza aggiornata con i prezzi noti. |
| `data/risk_history.csv` | Walk-forward senza sguardo al futuro (rifit ogni 63 sedute; base ferma tra un rifit e l'altro, ma causale). **Limite**: usa `champion_engine`, oggi A1; se in passato fosse stato scelto un campione con variabili extra, la scelta sarebbe a posteriori. |
| `features.vwce_series` | **Corretto**: livello in euro = livello VT in dollari / EURUSD (dollari per euro); testato con un caso numerico. Limiti da dichiarare: VT segue il FTSE Global All Cap (non All-World), chiude alle 22:00 contro le 17:30 di VWCE.DE (la giunzione usa un solo giorno di scala), ritenute sui dividendi diverse; VT con `auto_adjust=True` rende il rendimento con dividendi lordi. Si rifà con segmenti dichiarati nella Fase 3. |
| `fondamentali.LAG` | Utili/margini 150 giorni (realistico); mensili con ritardi dichiarati. Dati FRED **rivisti** (non in tempo reale): limite da dichiarare. |
| Pesi dell'Indice Armor (22/18/8/12/12/8/6/14) | **Limite**: scelti nel 2026 guardando la storia (adattamento a posteriori). Sono presentati come descrittivi, non come previsione verificata. |
### 1b. `verifica.py` (nuovo)
Brier, BSS, log loss, AUC, curva a 10 classi, errore di calibrazione, pendenza di calibrazione; finestre non sovrapposte (tutti gli sfasamenti); bootstrap stazionario (2.000 repliche, blocco medio ⌈h/5⌉); episodi; Diebold-Mariano con errori HAC e Holm; PBO con CSCV; copertura delle fasce, CRPS dai quantili, QLIKE; `regola_adozione()` con le soglie del protocollo. Test su dati sintetici con risultato noto (PBO ≈ 0,5 su configurazioni casuali, Holm su esempio noto, ecc.).
### 1c. Verifica rifatta 1994-oggi (una data ogni 5 sedute; 1.650 date; bootstrap 1.000 repliche) — `data/verifica_storica.json`, comando `python -m armor verifica` (rifatta ogni mese da `valuta-modelli`)
Calo (BSS rispetto alla frequenza storica con intervallo al 90%; episodi = crisi distinte):

| Bersaglio | Episodi | A1 | FHS | FHS+VIX | Differenza di Brier FHS+VIX − A1 [90%], p Holm |
|---|---|---|---|---|---|
| ≥5% in 7 sedute | 64 | +0,071 [+0,03; +0,12] | +0,100 | +0,100 [+0,06; +0,15] | −0,002 [−0,003; −0,000], p 0,077 |
| ≥5% in 21 sedute | 62 | +0,049 [+0,01; +0,09] | +0,064 | +0,070 | −0,003 [−0,006; −0,000], p 0,33 |
| ≥10% in 21 sedute | 20 | +0,048 [−0,01; +0,11] | +0,065 | +0,069 [+0,00; +0,13] | −0,001 [−0,002; +0,001], p 1,0 |
| ≥10% in 63 sedute | 15 | +0,031 [−0,05; +0,12] | +0,054 | +0,053 [−0,00; +0,12] | −0,003 [−0,009; +0,003], p 1,0 |
| ≥15% in 63 sedute | 13 | +0,030 | +0,072 | +0,067 | p 0,91 |
| ≥10% in 126 sedute | 12 | +0,034 [−0,05; +0,12] | +0,043 | +0,047 | −0,002 [−0,014; +0,010], p 1,0 |
| ≥20% in 126 sedute | 4 | +0,044 | +0,058 | +0,055 | p 1,0 |

- **Conclusione onesta**: la differenza FHS+VIX contro A1 (patch 24) **non è statisticamente solida** a 1, 3 e 6 mesi; solo a 7 sedute c'è un vantaggio piccolo (p con Holm 0,077). A1 stesso, alle soglie ≥10%, ha intervalli del BSS che includono lo zero: a 3-6 mesi non si distingue dalla frequenza storica. Pendenze di calibrazione: A1 0,64-0,88 (probabilità troppo estreme); FHS+VIX 0,86-1,03 (meglio).
- Indice Armor (logistica a una variabile, 2005-oggi, meno date): BSS +0,076 / +0,053 / +0,065 / +0,017 / −0,067 a 7/21/21/63/126 sedute; a 6 mesi peggiore della frequenza storica (pendenza 0,37).
- «Solo prezzi» (dd252, ma200, mom63): simile ad A1 (BSS 0,02-0,04), peggiore a 7 sedute (p Holm 0,08).
- PBO tra A1/Solo prezzi/FHS/FHS+VIX: 0,08 (7 sedute), 0,18 (5% 21 s), 0,74-0,96 (soglie alte): a lungo orizzonte il «migliore in campione» è spesso sotto la mediana fuori campione, cioè non c'è un vincitore stabile.
### 1d. `PROTOCOLLO_VERIFICA.md` (nuovo, versione 1 dell'8/11/2026)
Contiene ruoli, dati e metodo, le 12 varianti pre-registrate (V0-V2 × T0-T3), la **regola di adozione storica** (5 condizioni, Holm su 12, scelta tra varianti per CRPS → calibrazione → semplicità), conferma dal vivo (revisione descrittiva 10/5/2027, prima decisione 8/11/2028, finestre minime 24/8/4) e regola di ritorno ad A1. L'impronta SHA-256 viene scritta da `verifica.registra_protocollo()` in `data/protocollo_log.csv` al primo ciclo giornaliero dopo il rilascio.
### In app
«Quanto fidarsi» → nuova sezione «Verifica storica con margini d'errore» (tabella per bersaglio con BSS [90%], AUC, pendenza, differenza di Brier da A1 e p con Holm). Test 63 verdi.

## PATCH 28-29 (Fasi 2 e 7: motore unico di percorsi, 12 varianti, diario v3)
### Codice
- `percorsi.py`: dagli stessi percorsi (20.000 live, seme fisso per data, stessi numeri casuali per orizzonti e varianti) escono rendimento finale (quantili 5-95, P<0), perdita da oggi (soglie 5/10/15/20) e massimo drawdown. Orizzonti 5, 7, 21, 63, 126, 252 sedute. Errore Monte Carlo salvato (mostrato se > 0,5 punti); persistenza ed emivita del GARCH a ogni stima (oggi 0,989 → circa 63 sedute); curva della volatilità attesa a 252 sedute.
- 12 varianti pre-registrate (V0/V1/V2 × T0/T1/T2/T3), definizioni nel docstring e in PROTOCOLLO_VERIFICA.md §3. Test: coerenza per costruzione (orizzonti, soglie, drawdown ≥ perdita), caso deterministico, controllo delle code, V2 senza VIX3M non esiste, rapporti realizzata/implicita senza sguardo al futuro.
- `journal3.py` / `data/journal_v3.csv`: solo aggiunte, catena di hash, una riga per data/modello con versione del codice, parametri, ingressi (VIX, rapporti, data dell'ultimo dato di ogni serie chiave), tutte le probabilità e i quantili con errore MC; esiti in righe separate a scadenza (6 orizzonti). `journal3.verify()` chiamato nel ciclo giornaliero. Test con manomissione.
- Ciclo giornaliero: `percorsi.oggi()` (scrive `data/percorsi_oggi.json`), `percorsi.applica_adozione()` (cambia i numeri principali SOLO dove `data/adozione.json` indica una variante adottata), righe nel diario v3 per A1 e per la variante mostrata.
- App: «Scenari da 1 settimana a 1 anno» in Previsioni; «Motore di percorsi: regola di adozione» in Quanto fidarsi. Comando `python -m armor verifica-percorsi` (~15 min con il walk-forward, rifacibile).
### Verifica walk-forward 1994-oggi (1.650 date, 3.000 percorsi, parametri rifatti ogni anno) — `data/percorsi_verifica.json`, 48 prove nel registro
**Esito della regola di adozione: NESSUNA variante passa a nessun orizzonte. A1 resta il numero principale a tutti gli orizzonti** (`data/adozione.json` senza varianti adottate).
| Orizzonte | A1 BSS / pendenza | Miglior variante per CRPS | Differenza di Brier da A1 [90%], p Holm | BSS 94-12 / 13-oggi | Pendenza | Copertura 10-90 |
|---|---|---|---|---|---|---|
| 7 sedute (≥5%) | +0,071 / 1,01 | V1T0 | −0,0014 [−0,0026; −0,0003], 0,31 | +0,13 / +0,04 | 1,01 | 84% |
| 21 (≥10%) | +0,048 / 0,88 | V1T1 | −0,0004 [−0,0019; +0,0011], 1,0 | +0,08 / +0,02 | 0,90 | 84% |
| 63 (≥10%) | +0,031 / 0,71 | V1T1 | −0,0019 [−0,0084; +0,0046], 1,0 | +0,07 / 0,00 | 0,93 | 84% |
| 126 (≥10%) | +0,034 / 0,64 | V1T1 | −0,0012 [−0,0133; +0,0117], 1,0 | +0,07 / −0,01 | 1,04 | 84% |
- A 7 sedute l'intervallo è a favore delle varianti V0/V1 senza controllo, ma Holm (p 0,31) e PBO (0,76) bloccano; a 1-3-6 mesi gli intervalli includono lo zero.
- **Cosa migliora davvero (senza che passi la regola)**: calibrazione (pendenza 0,90-1,04 contro 0,64-0,88 di A1 a 1-6 mesi), fasce del rendimento ben centrate (copertura 10-90 tra 80 e 85%, 5-95 tra 91 e 94%), probabilità coerenti tra orizzonti e soglie, tre obiettivi dagli stessi percorsi.
- PBO tra le 12 varianti: 0,76 / 0,38 / 0,80 / 0,67; con le sole varianti con tutte le date 1,0 / 0,80 / 0,98 / 0,92. Le varianti sono quasi lo stesso modello (molto correlate), quindi il «migliore in campione» è praticamente casuale: coerente con l'assenza di un vincitore.
- **V2 (struttura a termine VIX/VIX3M) è peggiore**: a 3-6 mesi BSS negativo (fino a −0,19) e pendenza 0,16-0,38; il VIX3M esiste solo dal 2006 (copre 61-62% delle date di A1, quindi per protocollo non poteva essere adottato). Risultato negativo registrato.
- T3 (blocchi riscalati) è troppo largo/prudente (copertura 89-92%, pendenza 0,4-0,9 a 1 mese); T1 (tetto) e T0 quasi uguali a 7-21 sedute; T2 = T0 fino al giorno 63.
- **Controllo delle code (oggi, 20.000 percorsi a 252 sedute, curtosi in eccesso; storica a finestre non sovrapposte 126 sedute 2,9 e 252 sedute 1,2)**: T0 85 / 51 (percorsi da −100% a +2.941%); **T1 4,2 / 3,4 (min −74%, max +109%)**; T2 9,9 / 4,4; T3 0 (code sottili). La variante mostrata come sperimentale è **V1T1** (FHS+VIX con tetto alla varianza): CRPS medio normalizzato più basso (1,00003) tra le varianti con tutte le date.
- Oggi (8/11 dati del 6/11, V1T1): perdita ≥10% da oggi 11% (1 mese), 25% (3 mesi), 32% (6 mesi), 39% (1 anno); chiudere in negativo 42% / 36% / 31% / 27% (storico 38% / 33% / 29% / 25%).
### Dati nuovi (richiesta dell'utente dopo la patch 27)
- Dopo la patch 26 non c'era ancora un giornaliero lanciato: in `data/series` mancano ancora `vix6m`, `vix1y`, `dexuseu`, `sp_open/high/low`. **Non verificabile da qui se Yahoo abbia ^VIX6M/^VIX1Y.** Se mancano, l'esperimento VRP (Fase 6a) usa solo VIX/VIX3M e l'OHLC di ^GSPC; se manca anche l'OHLC si farà quando i dati arriveranno (workflow «Ricerca modello Armor»). Piano B euro: `eurusd` di Yahoo (già presente) al posto di DEXUSEU.
- File `top_ps.csv`, `top_pe.csv`, `top_fcf_yield.csv` (52 byte): NON sono vuoti, contengono 2 righe (7 e 8/11/2026): sono serie istantanee che si accumulano un giorno alla volta, quindi corte per costruzione.

## PATCH 30 (Fase 3: VWCE in euro con segmenti dichiarati)
- `serie_eur.py`: livello in euro = livello in dollari ÷ F (dollari per euro); F = DEXUSEU se presente, altrimenti EURUSD=X di Yahoo (oggi: **EURUSD=X**, perché `dexuseu` non è ancora scaricato). Test con un caso numerico (F noto) e verifica 1 + r€ = (1 + r$)·F(t−1)/F(t).
- Segmenti dichiarati (`data/serie_eur.json`): (b) VT convertito in euro 26/06/2008 → 28/07/2019; (a) VWCE.DE reale dal **29/07/2019** (primo dato scaricato; il piano diceva 23/07); (c) S&P 500 in euro dal 01/12/2003, solo robustezza, mai chiamato VWCE. Limiti scritti in app (FTSE Global All Cap contro All-World, orari di chiusura, ritenute).
- Sovrapposizione 2019-08 → oggi (379 settimane): correlazione dei rendimenti settimanali VT-euro / VWCE **0,89**; differenza di rendimento annuo (VWCE − VT in euro) +0,3 punti; volatilità annua 15% contro 16%. Quindi il segmento prima del 2019 è una stima.
- Motore di percorsi stimato sui rendimenti di VWCE in euro (V0T1, senza VIX; 4.640 giorni dal 2008): `serie_eur.oggi()` ogni giorno, `data/percorsi_eur_oggi.json`. Oggi: perdita ≥10% da oggi 8% (1 mese), 19% (3 mesi); chiudere in negativo 37% / 31%.
- **Confronto sugli esiti reali di VWCE in euro (luglio 2011-oggi, V0T1, 2.000 percorsi, perdita da oggi)**:

  | Esito | Episodi | BSS motore S&P in dollari | BSS motore su VWCE in euro | Differenza di Brier (euro − dollari) [90%] |
  |---|---|---|---|---|
  | calo ≥5% in 1 mese | 26 | +0,038 | −0,001 | +0,0046 [−0,0014; +0,0102], p 0,19 |
  | calo ≥10% in 1 mese | 6 | −0,015 | −0,031 | +0,0005 [−0,0011; +0,0020], p 0,63 |
  | calo ≥10% in 3 mesi | 7 | +0,010 | −0,095 | +0,0097 [−0,0003; +0,0205], p 0,07 |

  Conclusione: il motore sull'S&P 500 in dollari (storia dal 1950) prevede almeno altrettanto bene gli esiti di VWCE in euro; nessuna differenza è netta (pochi episodi), quello in euro resta un controllo. Il riferimento non cambia.
- App: «Quanto fidarsi» → nuova sezione «VWCE in euro» (segmenti, sovrapposizione, scenari in euro, confronto tra motori). Comando `python -m armor serie-euro`; rifatto ogni mese da `valuta-modelli`.
- Non fatto (bassa priorità, non verificabile da qui): scarico delle partecipazioni e dei pesi per paese dal sito Vanguard. Restano le stime «dalla capitalizzazione».
- Test 70 verdi.

## PATCH 31 (Fase 4: indice di affidabilità a segnali)
- `affidabilita.py`: cinque segnali con soglie fissate prima, nessun peso inventato; mostrati uno per uno in Oggi («Quanto è affidabile la stima di oggi»), salvati in `data/affidabilita.json` ogni giorno:
  1. Disaccordo: |FHS+VIX − A1| ≥ 5 punti e rapporto ≥ 2 su una soglia principale (`campioni.divergenza`).
  2. Dati vecchi: almeno una serie di `salute.KEY_SERIES` rossa.
  3. Situazione mai vista: distanza di Mahalanobis dello stato di oggi (8 variabili di A1 + VIX + spread BAA-10Y + curva 10Y-3M, dal 1990) oltre il 99° percentile delle distanze storiche.
  4. Errori recenti: Brier delle previsioni scadute del diario (1 mese, una per finestra non sovrapposta) peggiore della frequenza storica; attivo solo con almeno 12 finestre (oggi 1: «non ancora valutabile»).
  5. Instabilità: la probabilità principale a 1 o 3 mesi cambia di oltre 3 punti stimando il GARCH dal 1950, dal 1990 o sugli ultimi 15 anni.
- Livello: 0 segnali accesi = alta, 1 = media, 2 o più = bassa con l'avviso «Stima poco affidabile: …». Un segnale non valutabile non conta.
- Oggi (dati del 6/11/2026): **affidabilità bassa**: disaccordo (A1 5% contro 14% a 10 giorni, 3% contro 11% a 1 mese, 8% contro 24% a 3 mesi, 15% contro 32% a 6 mesi) e instabilità (a 1 mese la stima va da 12% a 20% secondo la storia usata); situazione mai vista spenta (distanza 4,1 contro soglia 8,9); dati: nessuna serie chiave rossa.
- Test: ogni segnale e il livello, instabilità con GARCH simulato, Mahalanobis su dati normali. 72 verdi.

## PATCH 32 (Fase 5: simulatore del PAC)
- `pacsim.py`: 1.000 percorsi di rendimenti mensili di VWCE **in euro** per 60 mesi (`data/pac_sim.json`, ~250 KB, copiato in `site/pac_sim.json`, rifatto ogni giorno con seme fisso per data): mesi 1-12 dal motore di percorsi condizionato a oggi (V0T1 stimato sui rendimenti di VWCE in euro, a blocchi di 21 sedute); mesi 13-60 bootstrap stazionario (blocco medio 6 mesi) dei rendimenti mensili storici in euro (221 mesi dal 2008; media storica **10,6% all'anno**: periodo favorevole alle azioni, dichiarato in app).
- App (Il mio VWCE e PAC → «Simulatore del PAC»): capitale, versamento mensile, giorno di acquisto (1-28; più tardi nel mese = meno rendimento nel primo mese), costo per acquisto, TER; dati salvati solo nel browser (`armor_pacsim_v1`). Due scenari sempre insieme: «storico» e «prudente» (−3 punti all'anno). A 1, 3 e 5 anni: percentili 5/25/50/75/95 del patrimonio, probabilità di stare sotto il versato, calo massimo del patrimonio (mediana e caso brutto al 10%).
- Confronto «continuo / sospendo 3 o 6 mesi» con le due ipotesi dette in chiaro (liquidità ferma, oppure investita tutta alla ripresa); il simulatore non suggerisce mai di sospendere. Esempio (5.000 € + 200 €/mese, scenario storico, a 5 anni): continuo senza pause mediana 24.370 €; sospendo 3 mesi con soldi fermi 23.935 € (meglio del «continuo» nel 7% dei percorsi), tutto investito alla ripresa 24.364 € (28%).
- TER predefinito **0,14%**: valore trovato su una fonte di stampa italiana (risparmioggi.it, 22/07/2026: dal 28/07/2026; prima 0,19%). **Da verificare sulla scheda Vanguard**, modificabile in app. I rendimenti storici del segmento VWCE sono già netti del costo, quindi applicarlo per intero è prudente.
- Messaggio per chi accumula in app: «i cali dei primi anni comprano più quote; il rischio pesa di più vicino al momento in cui si disinveste».
- Test: caso deterministico (rendimento costante → valore in forma chiusa), TER, costo per acquisto, scenario prudente, giorno di acquisto, sospensione, drawdown; percorsi senza valori oltre i limiti e con seme fisso; **JavaScript identico al Python** (test con browser). 75 test verdi. `sw.js` v14.

## PATCH 32-bis (controllo A sul simulatore del PAC)
- Nel simulatore `C` è il **valore di mercato oggi** di ciò che si possiede, NON il versato. Aggiunto il campo facoltativo «Costo storico» (`pskc`, parametro `K` in `pacsim.patrimonio`): «versato» = K + rata × mesi; se vuoto K = C (come prima). Etichette in app chiarite. Il valore del patrimonio non dipende da K (cambia solo il confronto «sotto il versato»).

## PATCH 33 (Fase 6a: esperimento VRP e HAR, in ombra)
- Regole scritte prima in `PROTOCOLLO_VRP.md` (impronta in `data/protocollo_vrp_log.csv`). Codice `vrp.py`, comando `python -m armor esperimento-vrp` (step nel workflow «Ricerca modello Armor», ~10 minuti, `continue-on-error`), risultati `data/vrp_ombra.json`, prove nel registro (`tipo = vrp1`), sezione «Esperimento: premio di volatilità» in Quanto fidarsi.
- Dati: apertura/massimo/minimo di ^GSPC da Yahoo. **Qualità**: prima del 2005 l'apertura coincide con la chiusura precedente (>93% dei giorni) → esperimento solo dal 2008; valutazione ogni 5 sedute dal 2011-01-03 (786 date). ^VIX1Y non esiste su Yahoo (nessun dato), ^VIX6M dal 2008 sì.
- Previsione di volatilità a 21 sedute (QLIKE, più basso meglio; differenza contro VIX [90%], Holm): VIX 0,391; HAR 0,303 (−0,088 [−0,130; −0,038], p 0,002); HAR+VIX 0,267 (−0,124 [−0,177; −0,057], p 0,001); VIX meno premio medio 0,455 (+0,064 [−0,042; +0,185], p 0,34). Il VIX sovrastima la varianza realizzata in media di 2,7 volte (premio al rischio).
- Probabilità (5 esiti, contro FHS+VIX; ΔBrier negativo = meglio): nessun modello ha l'intervallo tutto a favore su ≥3 esiti con Holm<0,10 → **«nessun vantaggio dimostrato»**. Il solo VIX come varianza è peggiore (calo ≥5% in 1 mese: +0,0047 [+0,0013; +0,0080]); VIX meno premio è peggio e poco calibrato (copertura 10-90 al 73%); HAR+VIX è a metà strada: meglio sulla chiusura in negativo a 1 e 3 mesi (−0,0009 e −0,0014, Holm 0,13 e 0,08) ma non sui cali. Resta tutto in ombra. Conclusione: prevedere meglio la volatilità non si traduce in probabilità di calo migliori con questo campione corto (15 anni, pochi episodi).
- Test 77 verdi. Se in futuro arrivasse ^VIX1Y o un'apertura vera pre-2008, serve un protocollo nuovo (versione 2).

## PATCH 34 (automazione e auto-diagnostica; riquadro «Quanto fidarsi» riscritto)
- **Riquadro affidabilità** (`affidabilita.py`, pagina Oggi): ora ha verdetto in parole («Stima poco affidabile oggi»), «In breve», «Come muoverti», una riga per orizzonte con la fascia «da A1 a sfidante» e il confronto col «normale» (es. «da 3% a 11%, da 0,6× a 2,1× il normale»), i cinque controlli spiegati (cosa misurano e cosa fare se accesi) e «Come leggere questi numeri». Nessun cambio di regole: stessi segnali e soglie. `data/affidabilita.json` ha il nuovo campo `orizzonti`.
- **Integrità del diario**: `journal3.verifica_estrema()` (rilegge il CSV senza pandas e ricostruisce la catena da GENESIS) → `(True, N, None)` o `(False, riga, "prev_hash non corrisponde" | "hash non corrisponde")` (riga = numero di riga nel file, intestazione = 1). `journal3.verifica()` = `(ok, n_righe, errore)`. `jobs.controllo_diario()` stampa `[diario] integrità ok: N righe, catena valida` oppure `[diario] ERRORE: catena rotta alla riga M — motivo` e fa `SystemExit(1)`; è chiamato dopo la scrittura del diario e a fine `tutto`. Il file `_h()` usa un dict, non itertuples: nessun bug da correggere.
- **Heartbeat** (`diagnostica.py`): `data/diagnostica.json` = {data_utc, ultima_previsione, giorni_da_ultima, fonti[{nome, ultima_data, giorni_ritardo, stato ok/warning/errore}]}. **I giorni sono lavorativi (lun-ven)**: sabato e domenica non contano; le festività di Wall Street non sono tolte (a Pasqua può comparire 1 giorno in più). Badge in «Salute dei dati»: verde 0-1, giallo 2-3, rosso da 4 («Diario fermo da N giorni» da 2, altrimenti «Diario aggiornato oggi»).
- **Avvisi**: da 3 giorni con `NTFY_TOPIC` → ntfy priorità alta `[Armor] Diario fermo da N giorni — controlla Actions` (al massimo uno al giorno); senza ntfy → campo `alert_diario` in `data/status.json` e banner rosso in Oggi. Da 4 giorni con `GITHUB_TOKEN` → issue su Stefo818/armor «[Armor] Diario fermo da N giorni» (se ne esiste già una aperta: un commento al giorno, nessun duplicato). Il workflow serale ha `issues: write` e `GITHUB_TOKEN`. Controllo indipendente: `python -m armor diagnostica` nel workflow «Agenda del mattino» (non scrive nel repo: usa solo ntfy e issue), così avvisa anche se il workflow serale non parte.
- **Backup**: `journal3.backup_settimanale()` → `data/journal_backups/journal_v3_AAAA-SS.csv` (una per settimana ISO), ultime 12, con `indice.json` {file, n_righe, hash_ultima_riga}. Chiamato da `tutto`.
- **Fonti**: attesa esponenziale tra i tentativi (2, 4, 8 s; 3 tentativi, più dei 2 richiesti). Se il download fallisce il file esistente NON viene toccato (si scrive solo a download riuscito); `status.json` ha ora `stato`: `ok` / `ritardo` (esiste ma non aggiornata) / `mai scaricata`. Le chiavi non-serie di status.json (`alert_diario`, `alert_diario_ntfy`) sono ignorate dai report.
- Test 87 verdi (nuovi: catena ok/rotta, uscita con errore, heartbeat, avvisi, issue senza duplicati, backup settimanale, stato fonte, riquadro affidabilità). `ruff`: i file nuovi o toccati non hanno errori di tipo F/E7/E9 introdotti da questa patch; il resto del progetto ha errori di stile preesistenti (non toccati).

## Automazioni attive
- **Workflow giornaliero** (lun-ven 23:30 UTC + di riserva 04:40 UTC): scarica i dati, calcola le previsioni, **scrive il diario v3** (A1 + percorsi, una riga per data e modello, idempotente), aggiunge gli esiti scaduti, verifica la catena, registra le impronte dei protocolli (PROTOCOLLO_VERIFICA e PROTOCOLLO_VRP), fa la copia **settimanale** del diario, scrive la diagnostica e gli avvisi, ricostruisce il sito.
- **Settimanale**: backup del diario (ultime 12 settimane). **Mensile** (workflow «Convalida mensile»): verifica storica, serie in euro, valutazione modelli. **Ricerca modello** (a mano o programmata): percorsi e **esperimento VRP** in ombra.
- **Controllo del mattino** (08:00 circa, lun-ven): `armor diagnostica`; avvisa anche se il giro serale non è partito.
- **NON automatico**: login AAII (serve un account), pesi e partecipazioni Vanguard (nessun download pubblico affidabile da qui), ^VIX1Y (non esiste su Yahoo), TER (da controllare a mano sulla scheda Vanguard). Le revisioni previste dal protocollo (10 maggio 2027; decisioni dall'8 novembre 2028) sono promemoria per te: nessuna decisione viene presa da sola.
- **Verifica in 2 minuti**: GitHub → Actions → il run più recente di «Aggiornamento giornaliero Armor» è verde? Poi nell'app → Storico → «Salute dei dati»: il badge dice «Diario aggiornato oggi» (verde). Se è giallo o rosso, controlla il log del run: cerca `[diario]` e `ERR`.

## PATCH 35 (riquadro affidabilità compatto)
- Il riquadro «Quanto fidarsi della stima di oggi» è chiuso di default: titolo, badge e una frase di sintesi con freccia «Dettagli ▾»; al tocco si apre il testo completo (come muoverti, orizzonti, cinque controlli). Solo `affidabilita.html()`, nessun cambio di regole. Test 87 verdi.

## PATCH 36 (barra Assistente colorata, notizie in italiano)
- Barra «Assistente Armor» in basso: sfondo indaco (#3b4fc4) con testo bianco, uguale in chiaro e scuro (`extra13.CSS`).
- `traduzione.py`: i titoli delle notizie (e quindi il ticker nella barra) sono tradotti in italiano in `news.run()` dopo l analisi: servizi web pubblici gratuiti senza chiavi (Google Translate pubblico, poi MyMemory), cache in `data/news/traduzioni.json` (un titolo si traduce una volta; max 4000), tempo massimo 150 s. L originale resta in `title_en`; se nessun servizio risponde il titolo resta in inglese e il ciclo non si ferma (log `[traduzione] N da cache, M nuovi, K non tradotti`). Non verificato dal cloud (nessun accesso a quei servizi): provare con il workflow «Notizie e analisi». Tema, sentimento e FinBERT usano ancora l inglese (traduzione dopo l analisi). Test 89 verdi.

## PATCH 37 (prezzi in diretta, grafici 1 ora/6 ore/1 giorno, Archivio dati)
- **Perché non era in tempo reale**: GitHub aggiorna ogni ~15 minuti e Yahoo **blocca il browser** (CORS: provato dal browser integrato, `Failed to fetch`), quindi il vecchio «aggiornamento ogni 30 secondi» del grafico non poteva funzionare. L'API pubblica di **onvista.de** risponde al browser (`/api/v1/instruments/FUND/ISIN:IE00BK5BQT80/snapshot` e `INDEX/ISIN:US78378X1072/snapshot`, qualità prezzo RLT = tempo reale; il VWCE su LS Exchange/Xetra/..., l'S&P 500 come «UBS Indikation», cioè indicazione in tempo reale sull'indice, che fuori orario di Wall Street segue il futures). `livefeed.py`: la pagina li legge ogni 15 s (solo con l'app aperta e visibile; dopo 3 errori ogni 60 s), aggiorna le due carte («● in diretta») e accumula i punti in `window.LIVETICKS`; il grafico li aggiunge. **Attenzione**: l'endpoint dei grafici storici di onvista risponde 403 con rimando alle condizioni d'uso: si usa solo il `snapshot` (uso personale, 15 s). Se un giorno onvista bloccasse, il sito resta sui dati GitHub (15 minuti) senza errori.
- **Grafici 1 ora, 6 ore, 1 giorno spenti per il VWCE**: quando vinceva una sede serale (L&S, Tradegate) il prezzo arrivava senza storico (`_pts`), quindi `intraday.json` non aveva il VWCE. Ora `live.best_vwce` usa lo storico della sede Yahoo più recente più l'ultimo prezzo della sede vincente. Per VWCE e S&P 500 i tre pulsanti restano attivi (se i punti sono pochi si riempiono dal vivo). Il sito è pubblicato dal workflow «Sito Armor» (ogni 15 minuti); `intraday.json` non è nel repository (si ricrea a ogni giro).
- **Archivio dati** (nuova pagina in app): catalogo di cosa si registra (da quando, giorni, ultimo valore, «storico completo» o «solo da oggi», «a pagamento altrove»), tabella giorno per giorno (ultimi 60 giorni) con scelta del gruppo di colonne (volatilità implicita, opzioni SPY, prezzi per sede e futures, sentimento e notizie, credito e macro, modelli), CSV completo `archivio_dati.csv`. Nuove registrazioni giornaliere: `data/archive/live_daily.csv` (VWCE per sede, spread tra sedi, futures, EUR/USD; scritto dal ciclo giornaliero) e riepilogo opzioni più ricco (`archive.riepilogo`: skew put 80%, call 105%, IV a ~7 giorni e alla scadenza più lontana, contratti, volume; la catena include ora anche scadenze a ~60/90/180 giorni). Le righe già registrate hanno solo le colonne vecchie (le nuove restano vuote). Test 92 verdi.
- Non automatico/da fare: VIX1Y non disponibile; storico opzioni e revisioni utili si costruiscono solo andando avanti.

## PATCH 38 — coerenza dei dati
- Schede VIX / S&P 500 / VWCE: niente più «Ieri / Sett. fa». Ora «Il 05/11 28,18 ▼ (−9,0%)»: chiusura precedente e chiusura di una settimana prima, con la data. Con prezzo in diretta il browser ricalcola (report.paint) riferendosi all'ultima chiusura salvata; a mercato chiuso mostra la chiusura salvata (non il prezzo del fornitore) e la variazione è sempre calcolata sulle nostre chiusure, non sul «prev» del fornitore (che per il VIX era sbagliato).
- VWCE di riferimento = Lang & Schwarz TradeCenter (ls-tc.de, strumento 1045625, sessione serale fino alle 23:00, allineata agli USA). Nuova serie `vwce_ls` (data/series/vwce_ls.csv, seme da gen 2026; `sources.fetch_ls`/`parse_ls`: solo giorni feriali, niente ripetizioni da weekend/festivi, niente punto provvisorio di oggi prima delle 23:05 Berlino). `features.vwce_display()` la usa per schede, calendario e grafico, riscalando Xetra prima della prima data. I MODELLI restano su Xetra (`vwce_series`). Se L&S non risponde da Actions resta l'archivio e si ricade su Xetra (stato `vwce_ls` in status.json). NON verificato da GitHub Actions: controllare dopo il primo ciclo.
- Calendario: in ogni cella il prezzo di chiusura sotto S e V; nel dettaglio del giorno «chiusura» per S&P e VWCE e riga «Chiusure del giorno» con VIX. (mappa.build_cal: colonne 13-15.)
- Put/Call: rapporto non valido (0) se un lato non ha contratti (archive.riepilogo) e righe <=0 ignorate in lettura (semafori._arch_series): niente più «0,00 / −100%».
- Controllo automatico `python -m armor audit-dati` (audit_dati.py, anche nel ciclo giornaliero, scrive data/audit_dati.json): VIX contro data/riferimenti/vix_utente.csv, date allineate, VWCE L&S contro Xetra, valori e salti plausibili.

## PATCH 39 — grafico di confronto (Grafici)
- S&P 500 e VWCE con linea continua; linee e pulsanti degli indicatori attivi con bagliore nel proprio colore (i spenti sono attenuati).
- Zoom per selezione: trascinando con mouse o dito in orizzontale si evidenzia un periodo e si ingrandisce (barra «Zoom: … Azzera zoom»); i pulsanti Periodo azzerano lo zoom; un tocco singolo mostra il riquadro valori. (confronto.py)

## PATCH 40 — grafico «Indice Armor contro i mercati» (PIANO_ESPANSIONE.md)
- confronto.py riscritto: linee continue e senza bagliore (il bagliore resta sulle icone dei pulsanti attivi); ~50 serie in 8 gruppi (mercati in alto in base 100: S&P, VWCE, Nasdaq, MWEQ, RSP, MSCI World, STOXX 600, emergenti, DAX, FTSE MIB, Nikkei, small cap; in basso rischio Armor e 8 famiglie, volatilità, credito/tassi, valutazioni incl. Buffett indicator, materie prime e cripto, sentimento/valute, mercato). Tutte accendibili, compresi S&P e VWCE. Serie senza dati non compaiono.
- Scorrimento: tasto destro + trascina, due dita (scorri e allarga/stringi per zoom), tasti ← →, pulsanti ◀ ▶; selezione con trascinamento = zoom; «Azzera zoom».
- infobox.py (window.armorInfo): scheda al passaggio del mouse (250 ms), pressione lunga o tocco su ⓘ; testi in glossario_serie.py (60 voci, test di copertura). Valori di riferimento (ott 2008, mar 2020, ott 2022, ultimo) calcolati dai dati.
- Nuove fonti in sources.YF: btc, eth, silver, natgas, urth, stoxx600, mweq (MWEQ.DE: se Yahoo non lo trova la linea manca); Put/Call storico CBOE (`putcall_cboe`, + archivio SPY).
- previsti.py: P/E e P/S previsti S&P 500 (yfinance su ~500 titoli, 1 volta/settimana dentro `tutto`; comando `python -m armor previsti`); la storia parte dal primo giro. NON fatto: versione VWCE (partecipazioni) — rimandato.
- confronto.json ~1,7 MB (440 KB compresso da GitHub Pages).
- sw.js cache armor-v40.

## PATCH 41 — pagina «Oggi» riordinata, Semafori ridisegnati, schede delle famiglie
- Nuovo ordine di «Oggi»: 1) Indice Armor + schede VIX/Put-Call/S&P/VWCE; 2) Semafori di oggi (nuovo); 3) valutazioni P/E-P/S, prossimo evento, grafico di confronto; 4) tutto il resto (Oggi cosa faccio, affidabilità, bilancio, ciclico, mappa, calendario).
- Semafori di oggi (semafori.oggi_html): barra proporzionale ok/attenzione/allarme (tocca → elenco), una pillola per gruppo (12 gruppi dei semafori; pallini colorati per indicatore; tocca → indicatori del gruppo con valore e frase), riga «Cambiati da <data>» da data/semafori_storia.csv (scritto a ogni build, idempotente per data; parte da oggi, il confronto compare dal giorno dopo).
- Mappa settimanale e pagina Indici: ogni intestazione ha la scheda (ⓘ, mouse fermo, pressione lunga): cosa misura, cosa comprende (lista indicatori e peso della famiglia da armor_index.GROUPS), come leggere i numeri, valori a dic 2007 / mar 2020 / ott 2022 / oggi; ogni indicatore: cosa misura, quando preoccuparsi, soglie, famiglia. Testi in mappa.FAM_INFO / ROW_INFO.
- Termometro Indice Armor: «Il 05/11 …» con le date reali (non più «Ieri»). Il riquadro dei 3 orizzonti (finestra Armor) usa ancora «Ieri / Sett. fa».
- Archivio opzioni SPY: la data è quella dell'ultima seduta USA chiusa; le righe salvate di sabato/domenica sono ricondotte al venerdì (archive.venerdi_se_weekend, anche in lettura).
- Pulizia ruff (F) in cruscotto.py. sw.js cache armor-v41.

## PATCH 42 — Notizie
- Nuova pagina «Notizie» (menu, dopo Oggi): novita.py; archivio degli ultimi 30 giorni dai file data/news/AAAA-MM-GG.json (deduplicato per titolo, ordine dal più recente), diviso per giorno (Oggi / Ieri / data), filtri (Tutte, Macro e Fed, Mercati, Aziende di VWCE, Settori e temi, Solo negative/positive), ricerca testuale, titolo in italiano con l'originale sotto, link, tono, fonte, temi. Dati in series/notizie.json (a richiesta) o incorporati nel file locale.
- Assistente: nuova scheda «Notizie» (le 12 più importanti + pulsante «Apri tutte le notizie»). Toccando il testo di una notizia nella barra in basso si apre l'Assistente sulla scheda Notizie (toccando il resto della barra, come prima).
- Barra in basso: cambio ogni 9 s (era 5), dissolvenza 400 ms, ferma con mouse o dito sopra (riparte dopo 3 s); notizie dalla più recente alla meno recente con data breve («oggi 14:20», «ven 06/11 17:00»), dopo indice ed eventi; window.TICKER ora è una lista di {t, n}.
- Nota: «divise per giorni» nella barra = data breve davanti a ogni notizia; la pagina Notizie ha le intestazioni di giorno.
- sw.js cache armor-v42.

## PATCH 43 — Regime di tensione
- PROTOCOLLO_REGIME.md (scritto prima dei risultati; impronta in data/protocollo_regime_log.csv): 4 varianti (V1 minimo a 20 sedute ≥45; V2 media a 60 ≥45; V3 pressione accumulata λ=0,97 su percentile espanso, attiva ≥0,80; V4 V3 × mercato ≥5% sotto i massimi), 4 esiti a 126 sedute (nuovo minimo, calo ≥10%, chiusura negativa, calo graduale), scelta su 2006–2012, verifica unica 2013–oggi, adozione solo se BSS>0 con IC90 sopra 0 + aggiunge informazione ad A1 + ≥4 episodi.
- src/armor/tensione.py: variabili, esiti, logistica walk-forward (riaddestro ogni 1° gennaio, purge 126), bootstrap stazionario, A1 walk-forward con cache data/regime_a1.csv, episodi, Kaplan-Meier, tabella per stato, robustezza (STOXX 50, Nikkei, VWCE), `run()` → data/regime_esperimento.json; `oggi()`, `box_oggi()`, `pagina()`, registro in ombra data/regime_ombra.csv (una riga al giorno, scritto da report).
- CLI `python -m armor esperimento-regime`; `jobs.tutto` lo rifà ogni ~30 giorni (veloce: ~20 s con cache A1).
- RISULTATO (09/11/2026): variante scelta V3; NON adottata. Nel walk-forward nessuna variante batte la frequenza storica (BSS verifica 2013–oggi negativi: V1 −0,08, V2 −0,07, V3 −0,10, V4 −0,25 sull'esito calo ≥10%); non aggiunge informazione ad A1; episodi V3 dal 2013: 2. Resta indicatore descrittivo «non verificato fuori campione». Dal 2013 la «tensione persistente» (V1 senza calo) ha avuto nuovi minimi nel 5% dei casi; l'effetto vero è nel 2000–2012 (soprattutto 2000–2003, un solo episodio lungo) e con S&P già sotto −5% dal massimo.
- Interfaccia: riquadro in Oggi (dopo i semafori), pagina «Regime di tensione» (menu dopo Indici: grafico S&P log con fasce, tabella per stato, episodi, curva di sopravvivenza, varianti, risultato del protocollo, ombra, altri mercati, nota PAC con esempio storico), serie «Regime: pressione accumulata» nel grafico di confronto (gruppo Rischio Armor) con scheda nel glossario.
- sw.js cache armor-v43. Test: 108 passed.

## PATCH 44 — Mercati
- src/armor/mondo.py: universi curati (ETF ~110 tra UCITS Xetra/Milano e USA, 11 settori SPDR + 14 temi, 30 cripto Yahoo, 16 futures, 47 ETF paese + 6 continenti, titoli = S&P 500 da Wikipedia con settore, copia in data/universo/sp500.csv), `rendimenti` (6 periodi: 1g, 7, 30, 91, 182, 365 giorni di calendario; in valuta locale e in euro con EURUSD; scarta movimenti giornalieri > +300% o < −95%), `costruisci`, `aggiorna` (yf.download a blocchi da 80, 15 mesi, auto_adjust) → data/mercati_mondo.json; pagina `block()` con pulsanti periodo / ▲▼ / euro-locale, 2 ciambelle, barre salite-scese per categoria, planisfero (d3-geo offline + confini Natural Earth 110m in web/d3geo.min.js e web/mondo.json), 6 continenti, barre top 10 e tabella fino a 50 con sparkline per categoria.
- CLI `python -m armor mercati-mondo`; workflow .github/workflows/mercati.yml (22:35 UTC feriali, salva data/mercati_mondo.json e data/universo); site.yml parte anche dopo «Mercati Armor».
- Dati: series/mercati.json caricato a richiesta. NON TESTATO con dati reali: da qui Yahoo non risponde (429), provato con dati finti (rimossi). Ticker non riconosciuti da Yahoo finiscono in `mancanti` nel JSON (stampati dal comando).
- Non fatto / limiti: settori STOXX 600 Europa non inclusi (ticker UCITS non verificabili da qui); ETF ~110 invece di ~250; Hong Kong e Singapore senza confini sulla mappa (troppo piccoli a 110m) ma presenti nelle tabelle; ciambella «aree geografiche» fatta sui 10 paesi (ETF), non sui titoli (universo S&P 500 = solo USA); universo titoli completo con small cap nella Patch 45.
- sw.js armor-v44. Test: 110 passed.

## PATCH 45 — Motore titoli (base per Saldi e Opportunità)
- src/armor/titoli.py: universo USA (Nasdaq Trader nasdaqlisted/otherlisted, senza ETF, test issue, SPAC, warrant, diritti, unità, privilegiate, fondi a leva/inversi) + estero con `yfinance.screen` (22 regioni, cap > 50 M, prezzo > 1); archivio prezzi incrementale (data/_cache, gz-pickle, 280 sedute, blocchi da 100, `10d` per i noti e `14mo` per i nuovi); `metriche` (rendimenti 1g/3g/1s/1m/3m/6m/12m, vol 63, volume relativo, controvalore 20 sedute, dd52, momentum 12-1, beta su SPY, flag anomalo); `liquidi` (prezzo ≥1, controvalore ≥500 mila, cap ≥50 M se nota, ≥120 sedute, niente anomalie); `completa_settori` (cache data/universo/settori.json); `top_json` (150 migliori e 150 peggiori per periodo, schema di «Mercati») → data/titoli_top.json; CLI `titoli-aggiorna`.
- src/armor/titoli_fond.py: Piotroski, Altman Z e Z'' (non per banche), mesi di cassa, diluizione, accruals, SUE, momentum 12-1, rendimento in eccesso, frecce ▲▼, rapporti (P/S, P/E, P/S e P/E previsti, EV/EBITDA, cap/RPO, RPO/ricavi), SEC EDGAR (`cik_map`, `rpo_da_facts` con filtro sulla data `filed`, `eventi_8k` con gli item 1.01…8.01; richiedono il segreto SEC_USER_AGENT), yfinance (`da_yf` con cache 7 giorni, `indicatori`).
- src/armor/titoli_eventi.py: dizionario eventi (Appendice B + altri), spam degli studi legali ignorato, importo dei contratti e % del fatturato, `riassumi`, `causa_calo` (settore contro azienda con β), temi tecnologici (12) con forza = 50% accelerazione notizie GDELT + 50% forza relativa ETF, catalizzatori ClinicalTrials.gov fase 2/3, etichetta «rischio binario».
- mondo.py: se data/titoli_top.json è recente (≤6 giorni) la categoria Titoli usa tutto il mercato invece dei soli S&P 500.
- CLI `titoli-prova NVDA` (src/armor/titoli_prova.py): stampa indicatori, RPO, 8-K e notizie classificate di un solo titolo (serve per controllare le fonti da PowerShell).
- Workflow titoli.yml (22:15 UTC feriali, 90 min, actions/cache su data/_cache, segreto opzionale SEC_USER_AGENT; poi lancia mercati-mondo e salva titoli_top.json, mercati_mondo.json, data/universo). site.yml parte anche dopo «Motore titoli Armor». .gitignore: data/_cache/.
- NON TESTATO su dati reali (Yahoo, Nasdaq Trader, SEC, GDELT, ClinicalTrials non raggiungibili da qui): solo test su dati finti per le parti di calcolo. Non fatto: contratti pubblici USAspending, raccomandazioni/revisioni EPS 30/90 giorni (resta raccomandazione e target medi), classificazione zero-shot con modello aperto (solo regole), 8-K classificati per titolo in classifica (la chiamata per ogni titolo la fanno Saldi/Opportunità sui candidati).
- sw.js armor-v45. Test: 115 passed.

## PATCH 46 — Saldi
- PROTOCOLLO_SALDI.md (pesi: solidità 30, qualità 25, natura del calo 20, valutazione 15, fiducia 10; tetti a 15; esclusi i bersagli di acquisizioni; impronta in data/protocollo_saldi_log.csv).
- src/armor/saldi.py: candidati (100 più calati per 1g/3g/1s/1m/3m/6m da titoli_top.json), punteggio Salute 1-100 (percentili nell'insieme dei candidati, nel settore per la valutazione se ≥8 titoli; ≥2 componenti disponibili), `tetti`, report a regole in italiano (perché è sceso / come sta l'azienda / perché potrebbe essere acquistabile / rischi + nota «non è una consulenza»), ETF più calati (da mercati_mondo.json, senza punteggio, senza 3g), registro data/saldi_registro.csv (30 per periodo al giorno), `verifica` per fascia di punteggio a 21 e 63 sedute contro SPY → data/saldi_verifica.json, `aggiorna()` (fondamentali yfinance con 4 thread e cache 7 giorni, SEC RPO e 8-K se c'è SEC_USER_AGENT, notizie Google News per nome azienda, classificate a regole) → data/saldi.json; pagina con pulsanti periodo, Azioni/ETF, filtri area/dimensione/settore, ordinamento, schede, dettaglio con grafico 6 mesi, componenti, report, indicatori con ⓘ, notizie con link; tabella «Quanto ha funzionato il punteggio».
- titoli.py: top_json ora include x3 (3 giorni), beta, k6 (grafico 6 mesi), paese, industria; mondo.py ne prende solo lo schema base.
- CLI `saldi-aggiorna`; titoli.yml lo lancia dopo titoli-aggiorna e mercati-mondo (timeout 150 min) e salva data/saldi*.
- NON TESTATO su dati reali. Non fatto: test storico con bilanci SEC dal 2012; confronto con la mediana a 5 anni del titolo; revisioni stime EPS; confronto contro ETF di settore nella tabella (usa SPY); traduzione dei titoli delle notizie (restano in inglese, con l'etichetta in italiano); percentili nel settore solo per la valutazione.
- sw.js armor-v46. Test: 117 passed.

## PATCH 47 — Opportunità (ultima patch del piano)
- PROTOCOLLO_OPPORTUNITA.md (8 fattori: revisioni 20, momentum 15, crescita 15, qualità 15, sorpresa 10, contratti 10, catalizzatori e temi 10, valutazione 5; filtri cap ≥300M, controvalore ≥1M, ≥3 analisti o dati SEC; impronta in data/protocollo_opportunita_log.csv).
- src/armor/opportunita.py: preselezione 600 per momentum, poi punteggio Potenziale 1-100 (percentili nel gruppo area+settore o nell'insieme, ≥4 fattori su 8), 3 motivi, catalizzatori, fasce di crescita lognormali 10-90 (1m, 3m, 1a, 2a; centro 7%/anno = ipotesi dichiarata finché non ci sono ≥30 scelte maturate), report «Perché è promettente / Cosa potrebbe andare storto», registro del sabato, storico previsto/reale contro VT con % dentro la fascia (si mostra anche se negativo), temi della settimana (GDELT + ETF contro VT).
- titoli.py: l'archivio prezzi include ora VT e gli ETF dei temi (esclusi dalle classifiche). titoli_fond.py: campo `valuta`.
- Pagina «Opportunità» (dopo Saldi, lazy: series/opportunita.json). CLI `opportunita-aggiorna` (sabato, workflow opportunita.yml, 120 min) e `opportunita-rinfresca` (nel lavoro titoli giornaliero). site.yml ascolta «Opportunita Armor».
- NON TESTATO su dati reali. Non fatto: test storico con bilanci SEC; accelerazione trimestrale; USAspending; reazione del prezzo dopo le trimestrali; il centro delle fasce è un'ipotesi.
- sw.js armor-v47. Test: 120 passed.

## PATCH 48 — Dati iniziali di Saldi/Opportunità e area Titoli/ETF in Mercati
- Nuova richiesta utente (7 lavori, ordine scelto: dati → grafico interattivo (49) → tooltip e spiegazioni (50) → icone raggruppate (51) → logo/font/restyling (52, con 3 bozze di font e logo da scegliere)).
- saldi.py: ricostruzione una tantum delle selezioni di 10, 7 e 4 giorni fa (prezzi di allora dall'archivio, bilanci di oggi) in data/saldi_ricostruito.csv, FUORI dalla verifica; sezione pagina «Selezioni dei giorni scorsi» (data, periodo, punteggio allora, prezzo allora, rendimento da allora). titoli.py: `ausiliari()`.
- opportunita.py: «Settimana scorsa (ricostruita)» (stesso metodo, `d["prec"]`, colonna «Da allora», data/opportunita_ricostruito.csv, esclusa dalle statistiche); `rinfresca` aggiorna anche «da allora».
- mondo.py (Mercati): nuova vista «Titoli azionari ed ETF» con più cresciuti e più calati affiancati, ricerca per nome/simbolo, periodi e euro/locale.
- Workflow titoli.yml e opportunita.yml salvano anche i file ricostruiti. sw.js armor-v48. Test: 122 passed.
- Saldi era vuoto perché saldi.json non è ancora stato creato dal lavoro «Motore titoli» (controllare Actions).

## PATCH 49-52 — Grafico interattivo, tooltip, navigazione, marchio e restyling
- 49: src/armor/grafico.py: grafico a canvas (zoom con rotella/pizzico, scorrimento a trascinamento, 1/3/5/10 anni/Tutto, tocco per leggere i valori) con serie selezionabili: S&P 500 con fasce di regime, VWCE, VT, Nasdaq 100, 12 maggiori titoli del VWCE (data/azioni/*.csv, comando `serie-azioni`, passo in titoli.yml), Indice Armor, VIX, rischi 1/3/6 mesi, spread, CAPE, curva, NFCI. Prezzi in base 100 log; indicatori a scala propria. Sostituisce il vecchio grafico in Regime di tensione (tensione.pagina). Serie extra in series/px_*.json via report.
- 50: mappa.py e infobox.py: bug dei popup (stato `pinned` duplicato tra copie dello script; chiusura immediata del 2° tocco su ⓘ; chiusura al passaggio verso il popup) corretti; popup a pannello in basso su schermi stretti; area di tocco ⓘ più grande; testi «cosa significa questo colore» (rischio basso = non aumenta il rischio, alto = lo aumenta).
- 51: src/armor/navigazione.py: 5 sezioni con icone SVG (Oggi, Mercati, Rischio, Grafici, Il mio piano) + sotto-pagine; le 18 pagine sono tutte presenti. parts.TABS_JS aggiornato (gruppo attivo, ultima pagina per gruppo).
- 52: src/armor/marchio.py (scudo con freccia + ARMOR con gamba della R a freccia, SVG incorporato), icone PNG rigenerate in web/, web/logo.svg, restyling (gradienti, ombre, tabelle, titoli). PROVVISORIO: Logo 1 + Font 3. Tre bozze di logo e di font in PROPOSTE_LOGO_FONT.html: se l'utente ne sceglie altre si sostituiscono marchio.py e le icone (generatore /tmp/brand/brand.py non nel repo).
- Non fatto: raggruppamento delle schede interne dell'Assistente (dock) in sezioni; NON TESTATO su dati reali né su telefono vero. sw.js armor-v52. Test: 124 passed.

## PATCH 53 — Correzione crash classifiche e logo A con freccia
- Bug (Actions «Opportunita Armor» e probabilmente anche «Motore titoli» → Saldi vuoto): mondo.rendimenti dava TypeError quando una serie iniziava pochi giorni dopo t0 (p0 None). Ora usa il primo prezzo (tolleranza 4 giorni) e restituisce None per prezzi non validi; titoli.top_json ignora le serie che falliscono; opportunita.aggiorna non ricostruisce più l'archivio prezzi (20+ minuti) ma esce con un messaggio se manca la cache (serve prima un giro riuscito di «Motore titoli Armor»).
- Logo: A in cerchio con la freccia in stile «gamba della R» (scende e risale), + ARMOR Font 3. Icone PNG e web/logo.svg rigenerati.
- Test: 125 passed. sw.js armor-v53.

## Patch 54 — Economia nel mondo
- `src/armor/economia.py`: catalogo di 180 indicatori (FRED, BCE, Eurostat; Banca Mondiale/FMI/BRI via FRED) per Mondo/America/Europa/Asia e 9 argomenti. Pagina `macro`: blocco aggiunto sotto «Liquidità e tassi della Fed» (sezioni esistenti invariate).
- Comandi: `economia-aggiorna` (scrive data/economia.json), `economia-prova` (elenca gli indicatori mancanti e quelli vecchi). Workflow `Economia Armor` (ogni giorno 04:20 UTC), nella lista di site.yml.
- Il CSV di FRED dalla sandbox si bloccava con l'intestazione «Mozilla/5.0 (Armor personal research)»: economia.py usa l'intestazione standard (con FRED_API_KEY usa l'API ufficiale). Se in Actions i dati FRED degli altri moduli risultano vuoti, provare lo stesso.
- Non verificato: Eurostat (fiducia dei consumatori europei: bloccato in sandbox, il codice è testato solo su dati sintetici), BCE intermittente (504).
- sw.js = armor-v54. Test: 128.

## Patch 55 — Inclinazione del mercato + dati per la verifica
- `src/armor/inclinazione.py`: tendenza di fondo (3 segnali) + breve termine (10 sedute) + verdetto di direzione a 1 e 3 mesi SOLO se i due periodi (1985-2012, 2013-oggi) concordano di almeno 4 punti sulla frequenza normale. Prova su 40 anni: con questi segnali il verdetto è quasi sempre «nessun segnale affidabile» (prima del 2013 il trend funzionava, dopo si è invertito; AUC fuori campione ≈ 0,5). Non è un bug: è il risultato misurato.
- Registrato ogni giorno in data/inclinazione_registro.csv (dentro `tutto`), verifica sugli esiti in data/inclinazione_verifica.json; blocco in cima alla pagina Previsioni.
- Opportunità: nuovo data/opportunita_registro_fattori.csv (+ ricostruito_fattori) con i punteggi dei singoli fattori, per capire in seguito quali funzionano.
- scripts/salva.sh: un percorso mancante non blocca più il salvataggio degli altri.
- Da fare (non fatto): rapporto mensile unico che confronti Saldi/Opportunità/Inclinazione con gli esiti reali; serve qualche settimana di dati reali.
- sw.js = armor-v55. Test: 130.

## Patch 56 — Direzione per situazione (sostituisce la logica della Patch 55)
- Analisi: l'«inversione dopo il 2013» era in gran parte un artefatto (2000-2012 = due soli orsi contati migliaia di volte; ~32 episodi indipendenti dal 1985, esito misto). Robusto in 3 epoche: PAURA (VIX>30, oppure VIX 25-30 sopra la media a 200 sedute) = di solito si compra; ORSO CONFERMATO (sotto la media da ≥40 sedute) = debole (2000-12 e 2013+; anni '90 pochi casi); Indice Armor ≥55 con prezzi sopra la media = mesi successivi buoni.
- `inclinazione.py` riscritto: situazioni, 3 epoche, verdetto solo se concordano in tutte le epoche valide (≥100 giorni e ≥3 episodi, soglia 3 punti). Registro nuovo data/inclinazione_registro2.csv. ATTENZIONE: le situazioni sono scelte guardando la storia (in-sample): la prova vera è il registro da oggi.
- Bug evitato: f-string con backslash non compila su Python 3.11 (verificare sempre con python3.11 -m compileall).
- sw.js = armor-v56. Test: 130.

## Patch 57 — Previsioni, Calendario, swipe, Assistente
- REGOLA PERMANENTE DELL'UTENTE: spiegare sempre in italiano semplice, senza acronimi (AUC, VIX…) o spiegandoli, con la «chiave di lettura» in apertura di ogni blocco.
- Menu a 7 sezioni: Oggi, Mercati, Previsioni (previsioni + quanto fidarsi), Rischio, Calendario (calendario + notizie), Grafici, Piano. «Notizie» e «Calendario» sono anche sotto-schede di Oggi (stessa pagina in due gruppi: TABS_JS gestisce il gruppo corrente).
- `previsioni_hub.py`: schede per 1 settimana/1 mese/3 mesi/6 mesi/1 anno (probabilità di rialzo vs «di solito», ventaglio dei casi), tabella di tutti i modelli (in uso e in ombra: simulazioni, A1, journal_shadow, modelli sui cicli, regime), storico lungo previsto→reale con colori rosso→verde (test sul passato dal 2000 + diario firmato) con filtri. Il vecchio contenuto di Previsioni è in un riquadro apribile in fondo. Sopra c'è il blocco «Inclinazione del mercato» della Patch 56.
- `agenda.py` + pagina Calendario: prossimi eventi spiegati, calendario completo, previsioni recenti colorate, notizie per giorno. Il calendario NON è più nel pannello Assistente (la scheda «Calendario» dell'Assistente porta alla pagina).
- Swipe col pollice: schede principali e sottoschede in sequenza (evita tabelle/grafici scorrevoli e canvas); nell'Assistente fra le sue schede.
- Assistente: grafica nuova (barra sfumata, schede a pillola, riquadri più curati). Finestra «Indice Armor» riscritta in modo semplice.
- Test: 133. sw.js = armor-v57. Non verificato: tocco vero su telefono (provato solo con eventi simulati in Chromium).

## Patch 58 (previsioni: matrice modelli, selettore mercato, tabella storica, finestra Indice Armor)
- previsioni_hub: matrice colorata modelli x periodi (10g, 1s, 1m, 3m, 6m, 1a) con selettore modello e riga Sintesi; tabella dettagliata a scomparsa.
- Storico: righe con barra fascia + pallino del reale + etichetta (Indovinata, Nella fascia, Fuori fascia, Opposto); pagella per periodo; corretto "sbaglio medio" (era x100).
- Selettore mercato: i modelli sono sull'S&P 500; il "reale" viene ricalcolato per VWCE, S&P pesi uguali (rsp), Nasdaq, DAX, FTSE MIB, Nikkei, IWM, EEM (e mweq, urth, stoxx600 se le serie esistono). STRUMENTI in previsioni_hub.py. Valute locali.
- armor_index.storia(): valore un mese fa, medie settimana e mese, giorni sopra/sotto 40; cruscotto.armor_window riscritta in italiano semplice.
- Non verificato: mweq/urth/stoxx600 (assenti nei dati locali), tocco reale su telefono.

## Patch 59 (icona app)
Marchio come icona (manifest, apple-touch-icon, `?v=2` per rompere la cache).

## Patch 60a (taratura + classifica)
- `PROTOCOLLO_TARATURA.md`, `taratura.py` (taratura annidata Platt/isotonica di A1 e FHS+VIX, fasce VIX, miscela), comando `python -m armor taratura` (step mensile in valida.yml, continue-on-error). Esito: la taratura peggiora, nessun numero adottato.
- `classifica.py`: voto 1-100 per modello (50 + 400 × BSS medio; peso del vivo n/(n+400)), storia in `data/classifica_storia.csv`, registrata ogni giorno da `jobs.tutto`, mostrata in Previsioni. Comando `python -m armor classifica`.
- Variante ombra `V1T1_HAR` nel motore di percorsi (`vrp.har_ultima`).
- Da fare: 60b (semaforo a 4/5 stati), 61-62 (grandi fondi: WRMFNS, COT, 13F, Form 4, 13D).

## Patch 60b (semaforo del rischio di calo, 5 stati)
`semaforo_rischio.py`: rapporto modello/normale (A1 e FHS+VIX; bersagli 1m≥5% e 3m≥10%), Verde<0,8·Giallo<1,3·Arancione<2,0·Rosso; Grigio se i due modelli divergono >60%; isteresi 3 sedute (Grigio/Rosso subito). Tabella storica dal 1990 (colori in ordine), stato in `data/semaforo_rischio_stato.csv`, aggiornato da `jobs.tutto`; tabella rifatta dal comando `taratura` (mensile). Mostrato in Previsioni. Dal 2013 i colori alti hanno visto meno cali del previsto (poche date): non corretto.

## Patch 61-62 (grandi fondi, peso zero)
`grandi_fondi.py` + `PROTOCOLLO_GRANDI_FONDI.md`: fondi monetari (FRED WRMFNS, aggiunta a sources.FRED), COT (storia scaricata dal 2006), percentile mobile 5 anni, prova a blocchi in due metà. Pagina nel contesto/Mercati, registro `data/grandi_fondi_badge_registro.csv`. NON fatti: 13F, Form 4, 13D (rete SEC non raggiungibile dal cloud di sviluppo), badge in Saldi/Opportunità. Da verificare su GitHub: primo scarico WRMFNS e COT 2006+.

## Patch 63 (completamento 60b-62)
- `sec_dati.py` (13F con pannello ex ante, Form 4, 13D da form.idx; incrementale, aggregati in data/grandi_fondi/), comandi `sec-sonda` e `sec-aggiorna`, workflow `grandi_fondi.yml` (sabato + manuale; segreto SEC_USER_AGENT). Provati SOLO su file finti: la prima esecuzione su GitHub («sonda») verifica le colonne reali (data/grandi_fondi/sonda.txt).
- `candidati.py` (curva VIX, accelerazione paura, distanza media 50; CMF non fatto: mancano volumi), `semaforo_mercati.py` (4 mercati su 6 con colori in ordine), badge a peso zero in Saldi e Opportunità.

## Patch 64 (Super Armor Index in «Oggi»)
`super_armor.py`: numero 1-100 (100 = mercato pericoloso) da 5 pilastri con pesi fissi: previsione 30 · Indice Armor 25 · economia reale 25 (8 serie con ritardi di pubblicazione) · paura e opzioni 20 · grandi fondi 0 (10 se superano la prova). Fasce 25/40/55/70. Blocco compatto in cima a Oggi (gauge, 5 anelli, frase che si espande, storico con ieri/settimana/mese e frecce, tabella di affidabilità). Storia ricostruita dal 2000 in `data/super_armor_storia.csv` (poi registrata ogni giorno da `jobs.tutto`), `data/super_armor_prev_storia.csv` (rapporti dei modelli dal 1990), prova in `data/super_armor_prova.json` (rifatta col comando `taratura`).
Esito prova: fasce in ordine (dopo «Pericoloso» calo ≥5% in 1 mese nel 36% dei casi, dopo «Sano» 9%); capacità di distinguere ≈0,69-0,70, come il miglior singolo pilastro (Indice Armor 0,70-0,72), non migliore. Economia reale: utile per la salute di fondo, quasi nulla per i cali di breve dal 2013.

## Patch 65 (correzioni SEC e CMF)
- `sec_dati.pulisci_ua`: il segreto SEC_USER_AGENT incollato con a capo/accenti rompeva le richieste («Invalid leading whitespace»); ora si pulisce da solo. 404/403 non si riprovano; elenco pagine SEC con 2 indirizzi e, se manca, nomi noti (trimestrali fino al 2023, a intervallo di date dal 2024); sonda prova i 6 pacchetti più recenti.
- Workflow `grandi_fondi.yml`: 6 giri da 10 pacchetti per fonte (salva dopo ogni giro) con limite 150 minuti sul passo, per la storia completa in una sola esecuzione.
- `sources.OHLC_IDS` include `sp_vol` (volume ^GSPC), `candidati.cmf` (flusso di denaro di Chaikin a 21 sedute).

## Patch 66 - Super Armor Index: nuova grafica
- `src/armor/super_armor_ui.py` sostituisce `super_armor.html` in `report.py` (il calcolo resta in `super_armor.py`).
- Tocco sul blocco: scheda con tre linguette (Sintesi, Storico, Come funziona). Tocco su un pilastro (riquadri o righe): scheda di dettaglio con analisi, elementi, metodo, glossario, mini-storico.
- Sintesi: spiegazione di Mercato (giorni e settimane) contro Economia (mesi) con scala e lettura combinata.
- Storico: periodi 1M-Tutto, cursore con data/valore/fascia, linee dei pilastri attivabili, S&P 500 sotto il massimo, statistiche, tempo per fascia, episodi simili, affidabilità.
- sw.js: armor-v65.

- Patch 67: grandi_fondi.py scarta le date duplicate nei segnali SEC (errore "duplicate labels").

## Patch 68 - Saldi e Opportunità: causa del calo, diluizione, comunicati, brevetti
- `titoli_eventi.causa_calo` ha il parametro `volrel`; nuovo tipo «opaca» (voto 35); «ignota» vale 60 o 70 o 62 secondo `quota`. `titoli.top_json` aggiunge `vr` (volume relativo).
- `titoli_fond`: `moduli_diluizione` (item «DIL» dentro `eventi_8k`), `rd_da_facts`, `comunicato_8k` (Exhibit 99.1 via index.json), `titoli_sec`, indicatori `rd_cap`, `rd_ricavi`, `rd_crescita`.
- `saldi.arricchisci(..., comunicati_max)`: comunicati come notizie, ricerca notizie anti-omonimi (`ev.filtra_omonimi`), facts SEC letti una volta.
- `brevetti.py` + workflow `brevetti.yml` (venerdì 22:00 UTC, opzione «solo prova»): abbina i titolari dei brevetti ai simboli. Non ancora provato su dati veri (qui nessuna rete): eseguire prima la prova e incollare l'esito. `data/brevetti_non_abbinati.csv` elenca i titolari da aggiungere a `data/universo/alias_brevetti.json`.
- Da fare (ora Patch 70, vedi sotto): imbuto a 4 canali, pesi v2 in parallelo (ombra) con regola di adozione scritta prima, bilanci SEC a più trimestri. Patch 71: test storico con dati SEC (ottimista: mancano i prezzi dei titoli usciti dalla Borsa).

## Patch 69 - Pagina «Grandi fondi», valore di confronto, variazione giornaliera del rapporto
- Nuova pagina `fondi` (Rischio → Grandi fondi), `src/armor/fondi_ui.py`: spiegazione, «tensione» 1-100 (quanto i segnali sono fuori norma, senza direzione), confronto Super Armor Index ufficiale vs con grandi fondi al 10% (`sai_ombra`), una scheda per segnale (percentile, variazioni, come leggere alto/basso, grafico interattivo con S&P 500, cosa è successo dopo, prova), glossario. I dati del grafico stanno in `data-d` dell'SVG (gli script JSON perdono gli attributi nel caricamento a richiesta).
- Riga «Grandi fondi» in Rischio → Indici e in Contesto; nel Super Armor Index il riquadro fondi mostra la tensione (peso 0 · in prova) e il confronto.
- `super_armor.py`: pilastro fondi = tensione; `ombra`, colonne `fondi` e `sai_ombra` nello storico; AUC di confronto in `valuta`.
- Variazione rispetto a ieri: P/E e P/S (prezzo live / chiusura precedente, `valuations.current` → `prev1`) e rapporto di Previsione (`semaforo_rischio.variazione`, serve il secondo giorno registrato in `semaforo_rischio_stato.csv`).
- Regola: i grandi fondi restano a peso 0 finché un segnale non supera la prova; decidere dopo qualche settimana guardando il confronto.
- Patch 71: fatta (vedi sotto); Patch 72: test storico.

## Patch 70 - Eventi scorrevoli con esiti (Calendario e Contesto)
- `src/armor/eventi_esiti.py`: elenco eventi scorrevole (rotellina/dito), ultimi 15 giorni + prossimi 30, frecce mese prima/dopo, pulsante Oggi. Eventi passati: atteso, reale, sintesi, verde vivo (positivo) / rosso (negativo) / grigio. Usato in Calendario (`agenda.eventi`, id evx-cal) e Contesto (`parts.context_section`, id evx-ctx).
- Trimestrali: stima analisti vs utile reale (Yahoo `get_earnings_dates`), salvati in data/eventi_trimestrali.json dal job giornaliero (`aggiorna_trimestrali`); i risultati compaiono solo dalle prossime esecuzioni.
- CPI, lavoro, Fed: reale da FRED; atteso = riferimento Armor (mese prima / media 3 mesi / tassi fermi) oppure consenso a mano in data/eventi_attesi.csv (data,tipo,atteso,testo). Non esiste consenso gratuito affidabile.
- Opzioni: nessun giudizio, solo reazione dell'S&P 500 con fascia attesa.

## Patch 71 - Opportunità: imbuto a canali, bilanci SEC a più trimestri, pesi v2 in prova
- `sec_trim.py`: ricavi e utile operativo a 12 trimestri dai companyfacts SEC con data di deposito (`asof` = nessun dato dal futuro; Q4 = anno − 3 trimestri). Indicatori: accel, leva_op, margine_op_var, svolta. Collegato in `saldi.arricchisci` (`ind[t]` li riceve).
- `opportunita.py`: pre-selezione 400 slancio + 100 ripresa + 100 volume (`pool`); `canali()` (slancio, svolta di bilancio, catalizzatori, insider) mostrati nella pagina; pesi v2 (`PESI_V2`, `FATTORI_V2`: + «svolta» 12%, «insider» 8%) calcolati in parallelo, scelte v1/v2 salvate in `data/opportunita_ombra_v1.csv`/`_v2.csv`; `valuta_v2()` applica la regola scritta in PROTOCOLLO_OPPORTUNITA.md (12 settimane a 1 mese, +0,5 punti su VT, positivo in entrambe le metà, 3 mesi non negativo) e scrive `data/opportunita_adozione.json`; `adottato()` passa i pesi v2 a ufficiali automaticamente. Comando `opportunita-valuta-v2`.
- Non fatto: acquisti dei grandi fondi per singolo titolo (serve abbinare i 13F ai simboli: CUSIP→ticker); insider usa il conteggio di yfinance (`insider_acq_90g`).
- Non verificato su dati reali: companyfacts SEC trimestrali (campi form/filed/start/end) e il ritardo reale di `da_yf`. Da controllare dal log del sabato («[opp] confronto pesi v1/v2»).

## Terreno (18 novembre 2026): pressioni lente su credito, famiglie, alternative sicure, flussi, imprese
- Protocollo scritto prima: `PROTOCOLLO_TERRENO.md`; esito: `ESITO_TERRENO.md`; prove: `scratch/terreno_prova.py` (risultati in `scratch/terreno_risultati.json`).
- **Esito: non utile per prevedere.** AUC in taratura 1994-2009 0,83 (6 mesi) e 0,85 (12 mesi); in conferma 2010-2026 0,49 e 0,47. Peso zero: non entra nelle previsioni.
- Codice: `src/armor/terreno.py` (21 variabili, ritardi di pubblicazione, standardizzazione sul solo passato; `aggiorna`, `carica`, `registra`). Scheda «4 · Terreno» in `segnali_ui.terreno_html`, pagina «Segnali di fondo». Job giornaliero: `jobs.py` (passo «terreno» prima di «crescita»). Stato in `stato_app.py`.
- Dati nuovi in `data/series`: `sloos_piccole` (DRTSCIS), `sloos_carte` (DRTSCLCC), `delinq_mut` (DRSFRMACBS), `tdsp`, `psavert`, `mortgage30` (aggiornati da `terreno.scarica`); schede nel glossario.
- Output: `data/terreno.json` (stato di oggi), `data/terreno_prova.json` (esito delle prove, letto dalla scheda), `data/terreno_registro.csv` (una riga al mese, per il giudizio futuro).
- Test: `tests/test_terreno.py`. Non verificato dal vivo: il download FRED delle 6 serie nuove dal job giornaliero (da questa sessione Python non raggiungeva FRED; curl sì). Controllare nel log «[terreno]».

## Crisi lente (18 novembre 2026): mesi e anni di sofferenza, non shock
- Richiesta dell'utente: uno strumento che avvisi delle crisi lente (2000-2014, liquidità, economia in sofferenza) e non dei cali da shock esterni (Covid, dazi, guerre). Protocollo scritto prima: `PROTOCOLLO_CRISI_LENTE.md`; esito: `ESITO_CRISI_LENTE.md`; prove: `scratch/crisi_lente_prova.py` (+ `crisi_lente_esplorativa.py`, solo ipotesi).
- Bersaglio: calo ≥20% in 2 anni e prezzo ancora sotto quello di partenza dopo 4 anni. Punteggio da 4 gruppi (valutazioni, credito, liquidità e tassi, economia); allarme sopra l'80° percentile della propria storia.
- **Esito per regola: non superata** (AUC 0,58 in taratura 1953-89 contro 0,89 in conferma 1990-2022; poggia su 2 episodi per periodo; controllo di specificità fallito). Peso zero. Funziona su 2000 e 2007-09 (allarme 24 e 13 mesi prima), non prima.
- Scoperta: prima delle crisi lente prestiti, moneta e produzione crescevano forte (boom, poi crollo). Ipotesi da verificare in avanti, non adottata.
- Codice: `src/armor/crisi_lente.py` (`calcola`, `aggiorna`, `registra`, `carica`); scheda «4 · Crisi lente» in `segnali_ui.crisi_lente_html` (pagina «Segnali di fondo», prima di «5 · Terreno»); job in `jobs.py` (passo «crisi_lente»); stato in `stato_app.py`. Dati: `data/crisi_lente.json`, `data/crisi_lente_prova.json`, `data/crisi_lente_registro.csv` (una riga al mese).
- Test: `tests/test_terreno.py` (riferimenti storici stabili, nessun dato dal futuro, registro, pagina).

## Crisi lente 2 (due chiavi, dal 1990) — 18 novembre 2026
- crisi_lente.py riscritto: Chiave 1 = min(Boom, Shock), Chiave 2 = Stretta, punteggio = max, percentili dal 1990, nessun parametro stimato. Soglie 65 (attenzione) e 80 (allarme).
- Esito: "non coerente" (allarme 80 mai acceso; AUC 0,78 sopra i sosia). Vedi ESITO_CRISI_LENTE_2.md. Oggi 72°: attenzione.
- Scheda in "Segnali di fondo" sezione 4; registro mensile data/crisi_lente_registro.csv. Test: tests/test_terreno.py (251 passati).

## Prossime ore in diretta (18 novembre 2026)
- Richiesta: sezione «Cosa aspettarsi nelle prossime ore» e prezzo aggiornati ogni 15 secondi.
- worker/armor-live.js: servizio gratuito Cloudflare (da creare a mano dall'utente). Legge VWCE (sede da data/live_worker.json, predefinita LS Exchange = sede di Trade Republic; poi Tradegate, Xetra), futures S&P 500, cambio e VIX; risposta con CORS, cache 5 s.
- ore.py: ogni orizzonte salva «qz» (99 quantili della distribuzione senza il salto) e ore.json ha «live» (coefficienti e soglie). ore_live.js (inserito da ore_ui._live) ricalcola salto, barre, giudizio e intestazione nel browser con i prezzi in diretta. Prova di coerenza JS/Python: scratch/ore_live_prova.py (differenze < 0,5%).
- Attivo solo quando data/live_worker.json ha «url» compilato; altrimenti pagina statica come prima.
- Limiti: futures e VIX da Yahoo arrivano con 9-15 minuti di ritardo; la forma delle oscillazioni (VIX, eventi) resta quella dell'ultimo calcolo (ogni 15 minuti); onvista/Tradegate non verificabili dal sandbox.
- live.py: la sede preferita vince se ha scambiato negli ultimi 20 minuti (anche per live.json).

## Fragilità e sentinella (19 novembre 2026)
- PROTOCOLLO_FRAGILITA.md: regole A, B e vendite in corso, prova 1990-2026, replay sul calo di oggi.
- worker/armor-live.js: aggiunta la sentinella (cron ogni minuto, ntfy da variabile NTFY_TOPIC); /sentinella = solo lettura per controllare.
- Da fare nell'app: scheda «Terreno fragile» sulla pagina Oggi; avvisi sulle notizie forti (solo come attenzione).
- 19/11 sera: la notifica «terreno fragile» non arrivava. Worker: anti-ripetizione ora basata su ntfy (la Cache API non funziona su workers.dev), aggiunta pagina /prova-notifica (manda un messaggio subito e mostra stato e lunghezza del nome canale), errori della sentinella nei registri. Canale ntfy dell'utente: armor-u4k04pkrkdpw1gpuvzsb (26 caratteri).
- 19/11 sera: scheda compatta «Allerta vendite» in cima a Oggi (allerta_ui.py + allerta_live.js), aggiornata ogni 15 secondi dal worker (campo «allerta» nella risposta). Tre stati: verde nessun segnale, arancio terreno fragile, rosso vendite forti in corso. Serve il worker aggiornato su Cloudflare e il lavoro «Sito Armor».

- 2026-11-21: Radar di fondo (modello_sistemico.py, etichetta «Non coerente», solo contesto) + regola «discesa a gradini» nel Worker (−1,5% futures o paura +15% in 60 min). Vedi ESITO_SISTEMICO.md. Da fare dall'utente: incollare nuovo worker/armor-live.js in Cloudflare; lanciare «Aggiornamento giornaliero Armor» poi «Sito Armor».

- 2026-11-22: Indice crollo (src/armor/indice_crollo.py), scheda in cima a Oggi con le fasce richieste
  dall'utente. Protocollo PROTOCOLLO_INDICE_CROLLO.md + emendamento 1 (solo crisi finanziarie),
  esito ESITO_INDICE_CROLLO.md. Etichetta «Non coerente» (cade R2: fascia viola con soli 41 giorni).
  Risultati chiave: nessuno dei 5 modelli nuovi batte l'Indice Armor in scelta; l'uso solido e' la zona
  fra -2% e -7% dal massimo (23-28% contro 6,5%); vendere sul rosso avrebbe reso +143% invece di +236%
  senza ridurre la perdita peggiore; al massimo di tutti gli 11 episodi l'indice era basso.
  Comando: python -m armor.jobs crollo. Da fare dall'utente: workflow «Aggiornamento giornaliero Armor»
  poi «Sito Armor».
- 2026-11-22 (2): emendamenti 2, 3, 4 del protocollo Indice crollo. Quattro tentativi di battere l'indice
  esistente nella zona entro il 5% dai massimi: tutti «Non coerente». Il migliore e' D1 (indice nel quinto
  piu' alto + un settore rotto oltre il 15%): 42,4% contro 21,5%, ma solo 3 episodi su 6 (prende 2000,
  2007, 2026; manca 2015, 2018, 2022) e serviva 4 su 6. Corretto un errore mio su R11 (era circolare).
  Aggiunta la riga «Settore piu' in difficolta'» alla scheda. DA FARE: chiave FRED_API_KEY nei segreti
  GitHub per avere hy_oas/ig_oas dal 1996 (ora solo dal 2023-11) e poter provare il canale credito.
- 2026-11-22 (3): trovato il motivo per cui hy_oas/ig_oas avevano solo 3 anni pur essendoci FRED_API_KEY:
  in sources.update_all il parametro full era onorato per Yahoo ma NON per FRED (riga 400 passava sempre
  _fred_start). Corretto. Aggiunti il comando `python -m armor storico` e il workflow «Recupero storico
  dati FRED» (workflow_dispatch) che riscarica tutta la storia FRED. upsert unisce, non sovrascrive.
  DOPO che l'utente lo lancia: rifare la prova del canale credito su tutti e 6 gli episodi.
- 2026-11-22 (4): hy_oas/ig_oas restano a 3 anni per licenza ICE, non per la chiave FRED ne' per il bug
  (che c'era ed e' corretto). Diagnostica: `python -m armor fred_test`. Il canale credito e' gia' coperto
  da baa10y dal 1986: variazione a 20 sedute AUC 0,6251 nella zona entro il 5% dai massimi, miglior
  singolo segnale strutturale ma sotto l'indice completo (0,7095).
  Scheda Indice crollo: numero colorato per fascia, tolta la scritta della fascia. Ordine in Oggi:
  «Cosa aspettarsi nelle prossime ore» dopo «Paura, protezioni e prezzi»; «Cosa fare oggi» dopo
  «Perche' si muove oggi».
- 2026-11-22 (5): chiuso il buco del credito da altre fonti. Nuove serie: hy_fondo (VWEHX dal 1980),
  gov_fondo (VFIIX), ig_fondo (VWESX), baa_d (DBAA dal 1986), aaa_d (DAAA dal 1983), con glossario.
  Timeout FRED 25->60s. Quattro misure di credito indipendenti stanno fra 0,58 e 0,62 nella zona entro il
  5% dai massimi: sotto l'indice completo (0,7095). I dati ICE non avrebbero cambiato nulla.
  Non preso: excess bond premium della Federal Reserve Board (dal 1973) - sito non raggiungibile dalla
  sandbox, lo sarebbe dai workflow GitHub.
- 2026-11-22 (6): audit esterno (GPT/Gemini) verificato. Due critiche al nostro codice CONFERMATE:
  (a) pesi M2 ambigui nel protocollo - calcolate entrambe le letture, differenza 0,0001, nessuna
  conclusione cambia; (b) bootstrap di per_fascia() rotto - rifatto a blocchi annuali: gli IC veri sono
  molto piu' larghi (fascia rossa 14,0% con IC [0,0-20,5]). R2 resta non superata.
  Aggiunte metriche operative (giallo: 26,2% dei giorni in allarme, precisione 11,3%, richiamo 68,1%,
  500 giorni di falso allarme) e il PREAVVISO: mediana 25 sedute, 9 episodi su 11, nel 2026 il 16 ottobre
  (26 sedute prima). Nuovo data/indice_crollo_registro.csv append-only per la verifica prospettica.
  NON fatta la v5 a tre livelli: il livello strutturale e' debole e serve prima la prova in avanti.
- 2026-11-22 (7): previsioni a ore corrette (PROTOCOLLO_MINIMI.md emendamento 1): la spinta di rimbalzo
  ora solo sopra la media 200gg e proporzionale allo scarto (prima fissa: a mercati chiusi dava 62%);
  etichette di direzione centrate sul 53% (la Borsa sale nel 53,6% dei giorni dal 1990).
  Workflow «Sito Armor»: aggiunto il controllo che il sito esista prima di spedirlo e un secondo
  tentativo di pubblicazione dopo 60 secondi (il deploy ogni tanto non trova l'artifact appena caricato).

## (8) 23 nov 2026 - grafici sui pilastri e scala unica
- Scala 40/60/80 e stesse tinte per Indice Armor e Super Armor in tutte le schede (soglie.py, armor_index.compute usa armor_tarato, registro resta sulla scala originale).
- grafico_indici.py: toccando un indice si vedono i suoi pilastri, toccando un pilastro si apre il suo grafico con tasto per tornare indietro. Indice Armor: 5 parti (paura, liquidita, rimbalzo, stress, ciclo; colonne a_* in titan_storia.csv, solo per mostrarle). Super Armor: 6 pilastri + 7 (fondi a breve) e 8 (Buffett) solo informativi, NON nel calcolo.
- Pagina Oggi: Paura, protezioni e prezzi spostata sopra La bussola di oggi.


## (9) 23/11/2026 · Valutazioni e ricerca libera
- Schede CAPE, P/E, Indice Buffett in «Paura, protezioni e prezzi» (colore per posizione storica 50/80/95%, grafico interattivo): grafico_indici.val_cards/val_cfg.
- Ricerca libera (PROTOCOLLO_/ESITO_RICERCA_LIBERA.md): unico candidato che passa P2 è «CAPE × sotto media 200 giorni»; implementato come spia informativa src/armor/spia_caro.py (non cambia l'Indice crollo).

## (10) 23/11/2026 · Anticipo Indice crollo
- Richiesta: l'indice deve avvisare PRIMA. Diagnosi: 71% reattivo; il giorno prima dei crolli finanziari era sotto 41 in 11 casi su 14.
- PROTOCOLLO_/ESITO_ANTICIPO.md: nessuna variante (massimo 5 giorni, media esponenziale, misto con predisposizione) passa la regola. Indice crollo invariato.
- Aggiunta riga «Terreno fragile» (src/armor/predisposizione.py) + registro data/predisposizione_registro.csv per la prova in avanti.
- Grafico: aggiunto Indice crollo, default attivi solo S&P 500, VWCE, Armor, Super Armor, Indice crollo; su telefono valori in una striscia sopra il grafico.

## (11) 23/11/2026 · Ricerca sfasata
- PROTOCOLLO_/ESITO_SFASATO.md: 396 variabili × 3 orizzonti sfasati, partenza da fermo. Solo il VIX supera il caso per i prossimi 5 giorni; settimane e mesi: nulla. Indice crollo invariato.

## (12) Accumulo dati per le ricerche future (23/11/2026)
Richiesta: registrare da ora quanti più dati possibili per migliorare il modello fra qualche mese. Fatto: `src/armor/accumulo.py` + comando `python -m armor accumulo [yahoo fred cboe_putcall intraday opzioni componenti]` + workflow `.github/workflows/accumulo.yml` (22:50 e 06:50 UTC nei giorni di Borsa, indipendente dal giornaliero, ogni fonte fallisce da sola). Cosa viene salvato: vedi `DATI_ACCUMULATI.md`; esito di ogni giorno in `data/accumulo_stato.json`. Provato dal vivo solo Yahoo (301/304 serie, 52/52 intraday, 503/503 componenti S&P 500); FRED, CBOE put/call e catene opzioni CBOE non sono raggiungibili dal sandbox: si verificano al primo lancio del workflow (controllare accumulo_stato.json). Nessuna di queste serie entra nei modelli. Glossario: serie x_/xv_/f_/cboe_pc_ hanno una spiegazione comune (glossario_dati._archivio).

## (13) Più dati e guida per il futuro (23/11/2026)
Aggiunte fonti in `src/armor/accumulo_extra.py`: BCE (CISS per paese, curve euro, tassi, cambi), OFR stress, curve ufficiali Tesoro USA, cassa Tesoro (TGA) e debito, aste, CFTC (posizionamento), Wikipedia (attenzione), GDELT (notizie), cripto (stablecoin, TVL, paura), NY Fed (SOFR/TGCR/BGCR con percentili), TSA, FINRA (vendite allo scoperto per titolo); in `accumulo.py`: OHLC di 52 strumenti, ~100 serie FRED in più, barre a 5 minuti ora in un file al giorno (prima un file al mese per strumento, riscritto ogni giorno: avrebbe gonfiato git). Solo BCE e Yahoo provati dal vivo; le altre fonti si verificano al primo lancio (leggere `data/accumulo_stato.json`). **Documento chiave per ripartire: GUIDA_TRA_SEI_MESI.md.**

## (14) Seconda ondata di accumulo (23/11/2026)
`accumulo_extra.py`: curva future VIX (`vix_futures/vx.csv`), AAII, mercati di previsione (`previsioni/`), dealer NY Fed (`dealer/`), fails SEC (`ftd/`), short interest FINRA (`short_interest/`), patrimonio e quote ETF (`etf_quote/`). `sec_dati.py`: `posizioni_complete()` + `salva_posizioni_complete()` salvano le prime 250 posizioni di ~200 depositanti 13F per trimestre (dal 2019) in `data/grandi_fondi/posizioni/AAAA.csv.gz` (workflow «Grandi fondi (dati SEC)»). Nessuna di queste fonti è raggiungibile dal sandbox: verificare con `data/accumulo_stato.json` e col log del workflow dei grandi fondi. Vedi GUIDA_TRA_SEI_MESI.md §8-9.

## (15) Terza ondata di accumulo (23/11/2026)
`accumulo_derivati.py` (30 indicatori `d_*` dai titoli dell'S&P 500, ricostruiti dal 2015 e verificati su marzo 2020; `di_*` dalle barre a 5 minuti) e `accumulo_extra2.py` (moduli SEC, parole di stress SEC, leva cripto, JGB, testi/giornali, retail, nuovi simboli Yahoo). 288 test. Fonti non raggiungibili dal sandbox: leggere `data/accumulo_stato.json`. Vedi GUIDA_TRA_SEI_MESI.md §10.

## (16) Wikipedia in altre lingue e Google Trends (23/11/2026)
`accumulo_extra2.aggiorna_wiki_lingue` e `aggiorna_trends` (+ `cuci_finestre`). Trends è fragile (429): leggere `accumulo_stato.json`. 289 test.

## (17) Nasdaq 100 in diretta + bozza concentrazione (24/11/2026)
Scheda «Nasdaq 100» in «Paura, protezioni e prezzi» (cruscotto.kpi_html, grafico `ndx`); livefeed onvista ogni 15 s ora include `INDEX/ISIN:US6311011026` (non verificabile dal sandbox: se onvista non risponde si resta sui dati di live.json ogni 15 minuti); `report.py` mantiene il «live» di ndx. Glossario: schede per le 16 serie Yahoo aggiunte il 23/11. SW armor-v89. **Concentrazione**: solo PROTOCOLLO_CONCENTRAZIONE.md (bozza), in attesa di approvazione dell'utente prima di calcolare o inserire qualcosa.

## (18) Concentrazione del mercato: esito (24/11/2026)
PROTOCOLLO_CONCENTRAZIONE.md (+Emendamento 1: periodo dal 1971, punto di rottura con tassi/credito/NFCI) e ESITO_CONCENTRAZIONE.md. **Nessuno stato dimostrato**: S1 (sbilanciato+accelera) è un indizio solo dal 1990, opposto prima; S3 (con rottura) quasi mai accade; la sola rottura di tassi e credito (S7) funziona meglio ma si indebolisce dal 2015. Nulla inserito nell'app oltre alla scheda Nasdaq 100; scheda informativa proposta, in attesa di conferma. Possibile protocollo nuovo: orizzonte 4-6 mesi.

## (19) Correzioni dopo il primo giro dell'accumulo + Sovraccarico del mercato (24/11/2026)
**Primo giro su GitHub** (33 min, riuscite 330/335 Yahoo, 52/52 barre, 503/503 titoli, BCE, OFR, curve, CFTC, dealer, FTD, SEC, cripto, JGB…). Corretti: FRED (`accumulo.fetch_fred_acc`: solo API, una richiesta ogni 0,7 s, attesa su 429, messaggio vero di FRED nell'errore; i codici che FRED dichiara inesistenti vanno in `data/accumulo_fred_invalide.json` e non si richiedono più; tolti WILL5000*, USD*MTD156N, OFRFSI); `_get` di accumulo_extra (UA riconoscibile per Wikimedia, attesa su 429, nessun nuovo tentativo su 400/403/404); TGA («null» come testo, paginazione), debito Tesoro (v2), TVL DefiLlama (`historicalChainTvl`), NY Fed SOFR (numero giorni scalato), RSS Fed (BOM/HTML), GDELT più lento, put/call CBOE tollerante, opzioni (intestazioni da browser + riserva Yahoo con delta/gamma Black-Scholes), short interest (403 = file non ancora pubblicato), AAII (intestazioni da browser; se resta 403 il sito blocca i server: non risolvibile). Le righe «Timeout (0:10:00)!» nel log sono solo il cane da guardia di `main()` (faulthandler ogni 10 minuti), non errori.
**Sovraccarico del mercato**: `src/armor/concentrazione.py` (stessa logica della ricerca, verificata: livello 0,576 e accelerazione 0,43 al 23/11). Quarto numero nel «Quadro di oggi» (`quadro._tessera_sovraccarico`), grafico a comparsa `sovr`/`sacc` in `grafico_indici`, registro `data/concentrazione_registro.csv` (una riga/giorno dal 23/11/2026), `data/concentrazione.json`, prezzi in `data/series/cn_*.csv`; agganciato in `jobs.tutto()` prima del report. Peso zero. Testi onesti: S1 dal 1990 8 episodi, salita tipica +11% in ~7 mesi poi calo ≥10% in 8/8 (giorno qualunque 65%); **riprezzamento**: calo tipico −5% in ~1 mese ma cali forti meno frequenti del normale (1/9 contro 27%): è assestamento, non crollo. Protocollo in avanti: `PROTOCOLLO_CONCENTRAZIONE_AVANTI.md` (dal 23/11/2026 al 23/05/2027, nessuna regola da cambiare; probabile esito «insufficiente»). SW cache armor-v90. 298 test.

## (20) Situazioni analoghe nel Sovraccarico (24/11/2026)
`concentrazione.analoghi`: i 300 giorni dal 1990 con livello e accelerazione più vicini a oggi (esclusi gli ultimi 6 mesi) → massimo, minimo e punto d'arrivo a 126 sedute, sull'S&P 500 (il VWCE ha storia troppo corta). Riga nella tessera del Quadro di oggi («6 mesi dopo casi simili: fino a +8% · giù a −2%»), testo completo nel grafico a comparsa, e colonne `an_*` nel registro giornaliero. Oggi: 12 periodi distinti; massimo tipico +8%, minimo −2%, a 6 mesi +5% (giorno qualunque +9% / −4% / +6%). SW armor-v91. 299 test.

## (21) Orizzonti 1 settimana / 2 settimane / 1 mese / 3 mesi (24/11/2026)
`concentrazione.ORIZZONTI` (5, 10, 21, 63, 126 sedute) → `analoghi` per ogni orizzonte; riga «Dove sarà, casi simili» nella tessera, testo completo (tipico + otto casi su dieci + giorno qualunque) nel grafico, colonne `an_<h>d_{p10,med,p90}` nel registro. SW armor-v92. 300 test.

## (22) Territori di rischio endogeno + modello a punteggio (24/11/2026)
Richiesta: avvisare quando ci si avvicina alle cause dei crolli di pancia (leva, credito, bolle, obbligazioni che drenano, Europa, dollaro) mettendo in relazione piu' informazioni. Protocollo scritto prima dei dati: PROTOCOLLO_TERRITORI.md (+ addendum con le 4 cause dell'utente, yen carry, modello A senza adattamento e modello B logistico). Esito: ESITO_TERRITORI.md. **Nessuno stato ne' modello supera la verifica (tutti «non supportato»)**: il modello B ha AUC 0,83-0,88 nel 1990-2014 e 0,40-0,47 dopo il 2015; il credito funzionava fino al 2014 e poi no.
Nell'app: `src/armor/territori.py` (run/leggi/striscia_html), striscia informativa nel Quadro di oggi (7 meccanismi caldi/freddi, nessun avviso di crollo), registro `data/territori_registro.csv`, `data/territori.json`, aggancio in jobs.py (prima della classifica). Peso zero. Test: tests/test_territori.py. SW armor-v94. Oggi: M1, M4, M6 caldi (K=3), punteggio 0,93, probabilita' modello B 6,7%.
Verifica in avanti 24/11/2026-24/05/2027: serve >= 6 episodi indipendenti; esito probabile «insufficiente».
Anche: layout compatto di «Paura, protezioni e prezzi» (commit fee2664, SW armor-v93).
(22b) Modello «per tipo di crisi»: scratch/tipi.py, esito in ESITO_TERRITORI.md (addendum). CREDITO «riconosce» (4/4 picchi, ma pochi episodi e tipi assegnati a posteriori), BOLLA «indizio», LEVA e VALUTE non supportati. Nell'app una riga sul tipo piu' simile oggi (oggi: bolla di prezzi, 62% delle ultime sedute), solo informativa. SW armor-v95.
(23) Sick Index (24/11/2026): al posto del Sovraccarico nel Quadro di oggi un riquadro con Indice Bolla (prezzi da bolla + concentrazione) e Indice Credito (credito e banche + stress europeo), 0-100, grafico interattivo al clic (figli: Sovraccarico e Prezzi da bolla; Credito e banche e Stress europeo), in rosso (>=80) i casi simili (salita/calo massimi a 6 mesi). Codice in territori.py (_sick, riga_sick, testo_sick), quadro._tessera_sick, grafico_indici (bolla, cred, b_m1, c_m3, c_m5). Il Sovraccarico resta calcolato e registrato. Oggi: Bolla 63, Credito 52 (in salita di 40 punti in 5 sedute). SW armor-v96.
(24) Quadro di oggi allineato con righe condivise (subgrid: numeri, nomi, descrizioni sulla stessa linea; su telefono tre numeri sopra e Sick Index largo sotto, titolo «Sick Index» a etichetta senza spostare i numeri). Indice Bolla e Indice Credito aggiunti al grafico «Indice Armor contro i mercati» (gruppo Indici Armor, accesi di default; glossario G["bolla"], G["cred"]). SW armor-v97.
(25) Difensivita' dei grandi fondi (24/11/2026): PROTOCOLLO_DIFENSIVITA.md + ESITO_DIFENSIVITA.md. I fondi non anticipano i crolli (DIF-L alto DR ~0, DIF-C alto +0,35 fino al 2014 e 0 dopo). Con fondi poco difensivi i cali sono molto piu' rari ma coincide col momentum. Nell'app nulla di visibile; src/armor/difensivita.py scrive data/difensivita_registro.csv (job giornaliero). Dati fondi monetari fermi al 05/10/2026: da controllare la fonte.
(26) 24/11/2026: prova della difensivita' come 7° pilastro del Super Armor: non adottata (peggiora fino al 2014, migliora dopo). Mostrata come settimo riquadro «Fondi (difensività)» con «senza peso» e grafico (chiave i9; data/difensivita.json). Sotto i pilastri del Super Armor ora anche i cinque pilastri dell'Indice Armor (titan_schede.combo_html). Fondi monetari: FRED WRMFNS si ferma al 05/10/2026 anche alla fonte; aggiunta fonte di riserva OFR (accumulo_extra.aggiorna_mmf_alt, serie mmfalt_ofr_tot) e prolungamento in difensivita.mmf_serie; da verificare su GitHub (voce mmf_ofr in accumulo_stato.json). SW armor-v98.
(27) 24/11/2026, telefono: Quadro di oggi con i cinque numeri (Indice Armor, Super Armor, Indice crollo, Bolla, Credito) su una sola fila (sotto 560 px: sottotitoli brevi, descrizioni lunghe nei grafici); «Cause dei crolli di pancia» ora a comparsa, chiuse di default; pilastri Super Armor e Indice Armor in elenco compatto (una riga per pilastro: nome, barra, valore, variazione; circa la meta' dello spazio), carte Indice Armor/Super Armor affiancate. SW armor-v99.
(28) 24/11/2026: ipotesi dell'utente «salita lenta dell'Indice Armor verso 40 poi esplosione»: PROTOCOLLO_SALITA_LENTA.md + ESITO_SALITA_LENTA.md. Provata su 1990-2020: non supportata (rischio piu' basso dopo la salita, non piu' alto). 2021-26 solo descrittivo: 2 casi su 7. Nulla nell'app. Aperta la domanda sulla velocita'.
(29) 24/11/2026: ipotesi «Indice Armor sale con il mercato = anticipa un crollo»: PROTOCOLLO_DIVERGENZA.md + ESITO_DIVERGENZA.md. Formalmente non supportata; esplorativo: sensibilita' alta (7 picchi su 9, p 0,002) ma precisione bassa. Nulla nell'app.
(30) 24/11/2026: velocita' dell'Indice Armor (+10 in 10 sedute sotto 60): PROTOCOLLO_VELOCITA.md + ESITO_VELOCITA.md. Indizio debole (segno positivo ovunque, IC include 0, DR <=0,08). Nulla nell'app (scelta mia, la regola avrebbe previsto una riga informativa: da confermare con l'utente). Ricontrollo in avanti da titan_storia.csv.
(31) 24/11/2026: convergenza di segnali deboli (idea mia): non supportata, il segno si rovescia nel 2005-2020. Unico dato solido ricorrente: indice fermo/senza segnali = meno cali. Prossima proposta: spostare l'app da "allarme" a "terreno sicuro" e provarla come regola di esposizione su VWCE.
(32) 24/11/2026: PROTOCOLLO/ESITO_ESPOSIZIONE: regola di esposizione su Indice Armor (8 varianti, costi e tasse): NON supportata, perde in tutte (verifica 2013-26: 3,09x contro 4,02x del compra e tieni, perdita massima quasi uguale). Da controllare: l'app non deve suggerire di vendere/ridurre in base all'indice. Prossimi: regole che non vendono (es. solo versamenti PAC piu' grandi in clima calmo / dopo cali), da pre-registrare.
(33) 24/11/2026: PROTOCOLLO/ESITO_VERSAMENTI: idea dell'utente «versa nei ribassi/nuovi minimi»: descrittivamente vera nel 2005-2026, falsa nel 1990-2004 (ribasso>=10%: +2% a un anno); come regola con riserva NON supportata (0,87x il piano classico in verifica). Il piano classico resta la regola da battere.
(34) 24/11/2026: PROTOCOLLO_LABORATORIO.md + src/armor/laboratorio.py: registro giornaliero data/laboratorio_registro.csv (6 ipotesi, congelamento 24/11/2026), verdetto automatico (in attesa / confermata / smentita / non conclusiva; servono 126 giorni e 6 episodi), semaforo «Terreno» (verde = nessun segnale e indice fermo; rosso = Bolla o Credito >=80; neutro altrimenti) nel Quadro, hook in jobs.py. Allerta vendite rinominata «Allerta cali improvvisi» (PROTOCOLLO_FRAGILITA emend. 2). sw armor-v101. Test: 311.
(35) 24/11/2026: REPORT_ARMOR_24_11_2026.md/.docx: report completo aggiornato (cosa fa l'app, come si calcolano Indice Armor, Super Armor, Indice crollo, Sick Index, Occasione, previsioni; tutte le prove). Sostituisce "Armor report tecnico completo.docx" (8/11, patch 25).
(36) 24/11/2026: Valutate le modifiche di ChatGPT (VALUTAZIONE_AUDIT_CHATGPT_24_11_2026.md). Adottato bis_dsr.py CORRETTO (BORROWERS_CTY, errori registrati, data di prima vista in data/bis_dsr_meta.json, peso zero) + aggancio sources.py. Laboratorio endogeno + placebo (scratch/armor_endogenous_*.py): nessun gruppo di variabili batte il caso. AUDIT tenuto come riferimento. Test: 318. Da fare dal vivo: lanciare le azioni su GitHub e controllare status bis_dsr_*; protocollo DSR solo con storia sufficiente.
(37) 24/11/2026: bis_dsr agganciato anche all'accumulo (passo "bis_dsr" in accumulo.py; accumulo.yml salva data/bis_dsr_meta.json; le serie stanno gia' in data/series). status.json resta salvato solo dal giornaliero (evita conflitti). Test: 318.
(38) 25/11/2026: PROTOCOLLO_INDICE_CROLLO_2 + ESITO_INDICE_CROLLO_2 (16 punteggi: 4 dell'utente + 6 dalla letteratura, da soli e misti). Nessuno batte l'indice attuale (V1: E1 0,673/0,759, soglia del caso 0,694). Senza distanza dal massimo +0,005 (rumore); CAPE nessun guadagno. Indizi (N5, N6 su settimane/mesi) solo per prova in avanti. Indice invariato.
(39) 25/11/2026: PROTOCOLLO/ESITO_MINIMI_CORRELAZIONE (video Casario, COR1M). Sostituto: correlazione a 21 sedute dei 9 settori dal 1999. Nessun punteggio batte l'Occasione (K1 «correlazione che rientra» solo in verifica: 0,68/0,77 contro scelta 0,51/0,49: indizio instabile). Picco di correlazione vicino al minimo (±10 sedute) solo 3 volte su 11. Occasione invariata. Da rifare con COR1M/COR3M reali (archivio dal 20/11/2026, ora 3 giorni; Yahoo non da' storia: cercare fonte Cboe).

(40) 25/11/2026 — Status index: Crollo (pesi V2, scelta dell'utente: tolta la distanza dal massimo), Minimi (ex Occasione), Stato (ex Terreno fragile, 1–100). Sette valori su una riga anche su telefono; riquadro «Status index»; ogni valore apre il grafico con intervalli 1S–Max, valori di ieri/1 sett./1 mese/3 mesi/6 mesi, medie e componenti cliccabili. Nuovo: src/armor/status_index.py → data/status_index.json (agganciato in jobs.py). Verifica: nella «Settimana a rischio» ora 17% (dal 2015) contro 6%. Minimi: numero alto = «minimo probabile» (colori verde→rosso come gli altri, da decidere se invertirli). Test: 322 ok.

(41) 25/11/2026 — Crollo × Stato: PROTOCOLLO_CROLLO_STATO.md (bbfc6d0) ed ESITO_CROLLO_STATO.md: nessun incrocio batte il Crollo da solo (5 giorni: 0,80; 21 giorni: prodotto/minimo 0,87 ma dentro l'errore e sotto la soglia del caso 0,853). Nuovo registro giornaliero data/indizi_registro.csv (src/armor/indizi_registro.py, agganciato in jobs.py): Status index e componenti, correlazione settori 21 sedute e «rientra», liquidità/condizioni finanziarie/rendimenti, Stato×Crollo, credito che si rovina. Grafico Minimi: spiegati i colori (rosso = minimo vicino, verde = lontano).

(42) 25/11/2026 — Accumulo: limiti di tempo per ogni scarico/fonte (36 min totali), fonti lente in fondo, stato salvato a ogni passo (il 25/11 tre fonti hanno bloccato 45 min). Minimi riletto «continua a scendere» (1 = ha smesso di scendere, 100 = discesa senza fine): PROTOCOLLO_MINIMI_2.md (5772f06) / ESITO_MINIMI_2.md: NON dimostrato (AUC ~0,5; con Minimi ≥80 il mercato è poi salito del 14% in 9 giorni). Mostrato con avviso. Formula: min(panico recente, 100 − svolta). Vecchia lettura resta come «Indice Occasione» nella Bussola.

(43) 25/11/2026 — Minimi = indice di fase (1 = lontano dai minimi verso nuovi massimi, 100 = verso un minimo). PROTOCOLLO_MINIMI_3/4/5 e ESITO_MINIMI_5: bersaglio «fondo davanti/alle spalle» su 14 mercati, solo crisi interne: E1 (modello logistico annuale + 5 segnali semplici) AUC 0,765 [0,74–0,79], S&P 500 0,768, 14/14 mercati >0,5. Nuovo src/armor/fase_minimo.py (scikit-learn, ~4 s). Nota: è soprattutto conferma di fondo già alle spalle; la vecchia «svolta» valeva già 0,77 sull'S&P 500 (i test su «scende ancora» avevano il bersaglio sbagliato). Oggi 89.

(44) 25/11/2026 — Grafico principale (confronto.py): aggiunte le linee Minimi e Stato (accese all'avvio) accanto al Crollo; le tre sono chiamate «(Status index)»; schede nel glossario (glossario_serie.py). Serie compatte di status_index.json: settimanali fino al 2022, giornaliere dopo.

## (45) 25/11/2026 — Super Armor versione 2 (economia nei prossimi mesi)
Il Super Armor mostrato nell'app ora è "il peggiore fra pilastro finanza (6 misure) e pilastro economia (7 misure)", percentile 1–100, serie giornaliera dal 1990 (src/armor/super_armor_2.py, dentro status_index.json). Scelto con PROTOCOLLO_SUPER_ARMOR_ECONOMIA.md fra 26 alternative: correlazione con l'economia a 6 mesi 0,61 (vecchio Super Armor 0,31, Indice Armor 0,07). Esito in ESITO_SUPER_ARMOR_ECONOMIA.md. Il vecchio SAI resta nei moduli interni. Da fare: rilanciare le Actions e verificare l'app.

## (46) 25/11/2026 — Schede con i pilastri dentro
Indice Armor e Super Armor (src/armor/titan_schede.py) sono due schede affiancate; ognuna contiene i propri pilastri cliccabili (grafico, medie 1 sett./1 mese/3 mesi, "com'era prima"). Armor: 5 pilastri. Super Armor v2: 2 pilastri (+ Fondi senza peso) e le 13 misure (6 finanza, 7 economia). Misura descrittiva su cosa descrive l'Indice Armor: scratch/armor_salute.py (nervosismo oggi 0,58, distanza dal massimo 0,54, calo nei 63 giorni dopo 0,23; il VIX da solo fa meglio sul nervosismo, 0,83).

## (47) 25/11/2026 — Tre medie in ogni scheda e grafico Nasdaq
Ogni scheda cliccabile (indici, pilastri, misure, senza peso) mostra sotto la descrizione: media storica, media nei mercati calmi (S&P 500 a meno del 5% dal massimo e nessun calo oltre il 5% nelle 63 sedute dopo), media nei 63 giorni prima di un crollo (non ancora sceso oltre il 10% e poi calo ≥15%; pochi episodi, ~245 giorni). Calcolo in grafico_indici.storia(). Risultato onesto: prima dei crolli Armor vale 42,0 contro 38,3 nei calmi, Crollo 29,8 contro 22,5: la differenza è piccola. Il Nasdaq 100 dal vivo (ndx) non aveva storico giornaliero: ora usa quello di nasdaq100 (sitedata.build).

## (48) 25/11/2026 — Medie «prima di un crollo» rifatte solo sui crolli endogeni
Prima: 63 sedute prima di qualunque calo ≥15% (compreso il Covid, esterno) = finestra larga e mista. Ora: media delle 20 sedute (4 settimane) fino al picco di ciascuno dei 12 crolli nati dentro la finanza (lista di PROTOCOLLO_TERRITORI.md; Covid escluso), ogni crollo pesa uno (grafico_indici.storia, PICCHI_ENDOGENI). Finestra: 10, 20, 40 sedute danno quasi lo stesso (episodi sopra i mercati calmi sui 4 indici: 25, 25, 27); si tiene 4 settimane (richiesta dell'utente e parità fra 2 e 4). Risultato: i valori restano bassi e NON è un errore di calcolo: Armor 41,6 (calmi 38,3; sopra i calmi in 8 crolli su 12), Crollo 29,0 (22,5; 5/11), Super Armor 51,4 (44,0; 6/11), Stato 52,5 (41,1; 6/11). Alti prima di 2000, 2007, 1997-98; bassi prima di 2010, 2011, 2018 (cali rapidi). Script: scratch/armor_prima_crollo.py.

## (49) 25/11/2026 — Super Armor con costi/famiglie, flash e Salute dell'economia
- Prova (PROTOCOLLO_SUPER_ARMOR_COSTI.md + addendum, ESITO_SUPER_ARMOR_COSTI.md): inflazione, petrolio, tassi, mutui e debiti delle famiglie NON entrano nel punteggio del Super Armor (peggiorano o non superano la soglia del caso). Sono pilastri senza peso («Costi e tassi», «Famiglie e mutui»), cliccabili. Candidata in prova in avanti: sa_w6 (media dei tre pilastri) nel registro giornaliero.
- Indicazioni flash (src/armor/super_armor_flash.py): frase su come è prevista l'economia, misure che spingono/rassicurano, fino a 10 flash.
- Nuovo indice «Salute dell'economia» (chiave sea, super_armor_2.py): 1-100, 100 = economia allo sfascio, peso uguale fra lavoro e produzione, costi e tassi, famiglie e mutui; sostituisce il vecchio Super Armor nella Bussola di oggi (cliccabile, con grafico, medie e pilastri). Oggi 88; AUC sulle recessioni 0,87 (0,98 con il solo lavoro e produzione).
- Accumulo: aggiunte serie FRED (TOTALSL, REVOLSL, MDSP, CDSP, DRTSPM, HHMSDODNS, HCCSDODNS, SLOAS, CPIAUCSL, ecc.); il registro giornaliero indizi_registro salva tutti i valori nuovi (sa_*, sc_*, sm_*, sea) e i grezzi (mutuo 30 anni, petrolio, inflazione, tasso Fed, debito famiglie, insolvenze).
- Sezione «Paura, protezioni e prezzi» spostata subito dopo il Quadro di oggi.

(50) 25/11/2026 sera: «Salute dell'economia» ricalibrata (src/armor/salute_economia.py): 16 misure (lavoro 7, PIL USA+euro 2, famiglie 7), retta calibrata su recessioni (100 = forti 2008-09/2020), costi esclusi dal voto; oggi ~15 (era 88 in percentile). Pilastro nuovo sa_pil. Protocollo/esito: PROTOCOLLO_SALUTE_ECONOMIA.md, ESITO_SALUTE_ECONOMIA.md. Serie f_clvmnacscab1gqea19 e f_totalsl nell'archivio e in FRED_EXT. sw armor-v114.

(51) 25/11/2026 sera: «Prima di un crollo» ora usa una finestra variabile per indice: mediana (fra i 12 crolli endogeni) delle sedute con cui l'indice supera 60 (se raro 50) entro 60 sedute dal picco; media dal momento dell'anticipo al picco; riga storia = 8 valori (…, sedute, soglia, crolli attivi). Mostrato nella scheda ("quanti giorni prima"). Risultato: finestre 46-60 sedute, medie ancora modeste (crollo 33,6 vs calmi 22,5) perché l'indice oscilla. sw armor-v115.

(52) 25/11/2026 sera: studio sui crolli ≥8% in 5 sedute (13 episodi dal 1990), 102 ipotesi pre-registrate (PROTOCOLLO/ESITO_ANTICIPO_CROLLI.md). Nessuna passa la soglia «migliore fra N»; ipotesi dell'utente (stallo sui massimi) contraddetta; gruppo coerente = volatilità che si allarga (VIX sopra media 60, ampiezza giornaliera 5/60) AUC ~0,72, anticipo 11-17 sedute. Indice Crollo già >60 da ~55 sedute in 6 crolli, non vede 2015/2018/2020. Prossimo: test in avanti / eventuale pilastro «volatilità che si allarga» (non adottato).

(53) 25/11/2026 sera: studio su 81 correzioni endogene 5%-oltre 20% (PROTOCOLLO/ESITO_ANTICIPO_CORREZIONI.md), 120 ipotesi: nessuna supera il caso (0,712); stallo sui massimi = nessun segnale; unico gruppo coerente = mercato «tirato» dopo salita rapida (AUC ~0,65); indici vedono solo le correzioni gravi (Super Armor 0,87), non le moderate (AUC <0,5). Prossimo: test in avanti, eventuale pilastro «mercato tirato» (non adottato).

(54) 25/11/2026 sera: ricerca libera 2073 singoli + 380 interazioni + combinazioni + 4 modelli walk-forward su correzioni endogene (A 81, B 32): nessun singolo supera la soglia; combinazioni top10/20/50 e modelli (media20, alberi50) passano in verifica (AUC 0,63-0,67, p corretto 0,02) ma l'allarme pratico ha precisione 13-15% < base 17%: non usabile. Segnale = mercato tirato (medie aziende). PROTOCOLLO/ESITO_RICERCA_1000.md. Prossimo: riconoscere l'inizio della discesa (E) o test in avanti.

(55) 25/11/2026 sera: ricerca da 10955 tentativi (10856 segnali + 99 modelli) su discesa e crolli endogeni (T1 5%/20, T2 8%/40, T3 discesa che prosegue): nessun singolo/coppia passa la soglia; modelli walk-forward passano con 20000 spostamenti (supplemento post-hoc): AUC 0,65-0,68, lift ~2 (T1), T3 0,65/1,47; segnale = volatilità recente alta (S&P 60 giorni), non anticipa il picco; copertura 31-46% delle correzioni. Registro giornaliero: vol20/vol60 S&P, percentili, dist_max20, allarme vol. PROTOCOLLO/ESITO_RICERCA_10000.md. Oggi: vol20 al 96° pct, S&P -7% dal max a 20 sedute.

(56) 25/11/2026 notte: ricerca estesa ~852000 tentativi (fase 1: 240056 segnali in gruppo P prezzi dal 1928 + macro lunghi e gruppo A dal 1990, incl. assorbimento/turbolenza/LPPLS/EWMA-HAR; fase 2: 612000 insiemi pesati; 198 modelli). Verifica pulita 1932-1989. Nessun segnale supera la soglia «migliore fra tanti» (0,80-0,87) ma la volatilità recente è confermata in 3 epoche (AUC ~0,67-0,69; lift 2-3; modelli addestrati sul vecchio 0,70-0,77 su dati nuovi). Non anticipa i picchi dopo calma (0% su 97 picchi; AUC giorni calmi 0,51-0,60, p 0,2-0,5). La sola vol60 fa quanto i raffinamenti. PROTOCOLLO/ESITO_RICERCA_200000.md. Prossimo (in attesa di approvazione): riga informativa «mercato agitato/discesa in corso» senza peso nell'indice; test in avanti.

(57) 26/11/2026: studio multimercato (PROTOCOLLO/ESITO_MULTIMERCATO.md): 23 borse, 109966 giorni calmi, 160043 tentativi (99977 segnali, 60000 insiemi, 66 modelli). Segnale debole ~0,58 su mercati mai usati ma non regge nello stesso gruppo dopo il 2008 e sparisce vicino ai massimi (0,41-0,54): nessun preavviso del picco da calma anche con 23 mercati. Un miliardo di tentativi non eseguibile/utile; servirebbero dati diversi (posizionamento, flussi, liquidità). Prossimo: riga informativa «mercato agitato» (in attesa di approvazione), test in avanti.

(58) 26/11/2026 - Scheda Super Armor/Indice Armor: indicazioni flash a scomparsa (chiuse di default); tessere piu' compatte con barra colorata a sinistra, valore colorato e freccia rossa/verde su TUTTE le misure (per le misure lente si usa la variazione dell'ultimo mese o 3 mesi); cache app armor-v116. Archivio DTCC completo: workflow dtcc.yml + src/armor/accumulo_extra3.py (file interi nella release dtcc-raw), da lanciare a mano la prima volta.

(59) 26/11/2026 - Prova PROTOCOLLO_CROLLO_PRIMA / ESITO_CROLLO_PRIMA: nessun candidato (nemmeno con CISS e titoli di Stato UE) alza l'indice Crollo prima dei crolli in verifica; il numero 33,6 e' +11 punti sopra i mercati calmi (22,5), la media storica 36,1 inganna perche' include le discese in corso. Cambiato solo il testo della scheda. Glossario: prefissi cboe_, ff_, dtcc_ (le serie sono arrivate dalle Actions). armor-v117.

(60) 26/11/2026 - Finestra 'prima del crollo' a 10 sedute (+ media ultime 5) in tutte le schede. PROTOCOLLO/ESITO_REAZIONE_RAPIDA: nessun candidato adottato; il 2 (VIX9D, VVIX) e' il piu' promettente (5 sedute, 74% della discesa davanti, 9% falsi allarmi) e va nel registro in avanti (colonne crollo_rapido e crollo_rapido_allarme in indizi_registro). Errori miei dichiarati nell'esito (segno regola (a), 'nessun allarme'). REPORT_INDICE_CROLLO_26_11_2026.md. armor-v118.

(61) 26/11/2026 - PROTOCOLLO/ESITO_GEMINI_UNIFICATO: formula di Gemini (30% terreno, 35% anticipo, 35% innesco; adattata: cape_m, baa10y). Non accettata solo per lo stacco in selezione (9,6 contro 12,5); in verifica e' molto meglio dell'attuale (stacco +8,9 contro -7,8, AUC 0,63 contro 0,41, protezione 0,62 contro 0,41, falsi allarmi 4,6% contro 5,0%). In registro in avanti (crollo_unificato, soglia 64,2). Va deciso fra 6 mesi. armor-v119.

(62) 26/11/2026 - Su richiesta dell'utente si e' provato a sostituire il Crollo con la formula di Gemini (G1): ricalcolata la tabella per zona, G1 NON separa i giorni rischiosi (verde 27,9% vs giallo+ 24,8% di -10% a 60 sedute; vecchio 9,6% vs 55,9%). Ibrido 50/50 provato (PROTOCOLLO/ESITO_IBRIDO): nessuno passa. Indice app invariato; codice v3 in git stash. DECISIONE DELL'UTENTE DA PRENDERE: tenere il vecchio, mostrare G1 come riga 'in prova', oppure sostituire comunque.

(63) 26/11/2026 - Varianti dell'Indice crollo in app (sw armor-v120). Nuovo src/armor/crollo_varianti.py: Formula di Gemini (V2b), Gemini + indice attuale (K3), Gemini + attuale + allarme veloce (K4), Allarme veloce, Indice unificato di Gemini (G1); stesse fasce/colori del Crollo, dal 2002. status_index.calcola le aggiunge come serie; la finestra del Crollo mostra il gruppo «Varianti in prova» (ognuna cliccabile con grafico interattivo, torna a Crollo); confronto.py le ha nel grafico generale (gruppo Indici, spente all'inizio); glossario_serie le descrive. L'indice mostrato NON cambia: nessuna variante ha superato tutti i criteri (ESITO_CROLLO_V3, V3B, V2MOLT, V2RAPIDO, GEMINI_UNIFICATO). Test registro in avanti per K3/K4 ancora da impostare. Copie nel Project dei nuovi PROTOCOLLO/ESITO: da rifare.

(64) 05/12/2026 - Accumulo DTCC riparato. Causa: la release dtcc-raw aveva gia' 1000 file (limite GitHub), quindi ogni caricamento falliva e i tentativi lunghi (4 x fino a 6 minuti per lotto) portavano al timeout del job: dal 26/11 niente riepiloghi salvati (job "cancelled"). Ora: scripts/dtcc_carica.sh usa release a rotazione dtcc-raw-2, -3... (<900 file), 3 tentativi brevi, timeout 900 s per lotto; dtcc.yml salva i riepiloghi PRIMA del caricamento, passaggio di caricamento con timeout 75 min, elenco archiviati salvato dopo; tolte le sezioni sempre 403 (cambi CFTC, Canada). I vecchi 1000 zip restano in dtcc-raw (letti come "gia' archiviati"). Controllare la prossima esecuzione: passaggio "Carica i file interi" deve finire e data/dtcc_archiviati.txt comparire.

(65) 05/12/2026 - Accumulo continuo: scripts/sentinella.py + .github/workflows/sentinella.yml (ogni 6 ore): controlla l'ultima esecuzione riuscita di accumulo/DTCC/aggiornamento giornaliero (se in ritardo li rilancia da solo), fonti senza dati, serie che smettono di aggiornarsi (base: 117 gia' ferme il 05/12, in data/sentinella_stato.json), dimensione del repository e archivi quasi pieni; avvisi ntfy una volta ogni 24 ore. accumulo.yml ha un terzo orario di recupero (11:20 ogni giorno) e un segnale di vita opzionale (secret HEARTBEAT_URL, servizio esterno tipo healthchecks.io). Da fare con l'utente: (a) creare il controllo esterno e metterne l'indirizzo nel secret HEARTBEAT_URL; (b) copia di sicurezza fuori da GitHub (PC o NAS). Dati non piu' aggiornati dalla fonte: cape/Shiller (2023-09), putcall Cboe (2019), alcune serie FRED.

(66) 05/12/2026 - Controllo di riserva FUORI da GitHub: attivita' pianificata di Claude (ogni giorno 07:43 e 19:43 UTC, avvisi push sul telefono, in modalita' automatica) che legge le esecuzioni di accumulo/DTCC/sentinella/aggiornamento giornaliero, rilancia quelle in ritardo (gh api .../dispatches) e legge data/copertura.json. Id attivita': trig_01CKfyHK9dnsmUBojED8jCyV. Ancora da fare quando l'utente ha il PC: copia di sicurezza giornaliera di repository e archivi grezzi su PC/NAS (protegge dal blocco dell'account GitHub). Il 30/11 e' un giorno perso per le fotografie del momento.

(67) 05/12/2026 - Registro delle concordanze: src/armor/concordanza.py, scritto in data/concordanza.json a ogni status_index.aggiorna (daily). Per ogni calo dell'S&P 500 (picco seguito da -8% entro 40 sedute, dal 2002, 16 episodi) e per ogni indice (Crollo, V2b, K3, K4, Allarme veloce, G1): valori a -10/0/+5, massimo, sedute fra avviso (>=60) e picco, parte di discesa ancora da fare, esito; falsi allarmi (tratti >=60 per 3+ sedute senza -5% nelle 40 successive). Risultati 2002-2026: Crollo attuale 3/16 avvisi prima del picco, 2 mai avvisati, 35 falsi, protezione 0,43; V2b 8/16 prima, 48 falsi, 0,59; Allarme veloce 0 mai mancati ma 79 falsi, 0,71; G1 9/16 prima ma 107 falsi. Da fare: mostrare il registro nell'app e aggiungere note a mano sugli episodi.

(68) 05/12/2026 — Aggiunte due varianti in prova al Crollo: T1 "Doppia conferma" (min fra attuale e allarme veloce) e T2 "Avviso presto" (max fra Gemini e allarme veloce), vedi ESITO_CROLLO_DUESTADI.md. Stesso trattamento delle altre: finestra Crollo, grafico generale, registro concordanze. sw.js armor-v121. L'indice Crollo mostrato resta quello attuale.

(69) 10/12/2026 — Classifica 1-10 di tutti gli indici (scratch/classifica_indici.py, esito in scratch/classifica_indici_esito.json): anticipo, affidabilita' (AUC dal 2015), falsi allarmi, protezione, robustezza (giudizio). Voto = 25% anticipo + 30% affidabilita' + 20% falsi + 15% protezione + 10% robustezza. Primi: Avviso presto 7,3; Crollo attuale 6,6; Formula di Gemini 6,6; Allarme veloce 6,5. Nessuno oltre 7,3: tetto dell'AUC a ~0,70. Non ancora nell'app.

(70) 10/12/2026 — Prova 'T2 attivato solo con Crollo teso' (ESITO_CROLLO_ATTIVAZIONE.md): dimezza i falsi allarmi (8,1% contro 16,2%) con stessa AUC e protezione, ma toglie l'anticipo (-4,9 contro -2,3); non passa nessuna serie di criteri; nulla cambia nell'app.

(71) 10/12/2026 — Prova 'T2 con persistenza' (ESITO_CROLLO_PERSISTENZA.md): taglia i falsi allarmi (81->30 con P5) ma perde anticipo (9->4 episodi prima del picco); nessun candidato passa; T2 resta com'e' in prova.

(72) 10/12/2026 — «Allerta precoce» nel riquadro Status index (in prova): riga con Avviso presto (T2) a due livelli. Attenzione = T2 ≥ 60; Confermato = T2 ≥ 60 da 5 sedute di fila OPPURE Crollo ≥ 50 (combinazione NON pre-registrata). Nuova serie crollo_conf (crollo_varianti.py), blocco out["oggi"]["allerta"] in status_index.py, riga in quadro.py, sw.js armor-v122. Numeri descrittivi del registro (16 cali): Avviso presto 9 prima del picco / 81 falsi tratti; Confermato 4 prima / 45 falsi; Crollo attuale 3 / 35. Da verificare in avanti.

(73) 11/12/2026 — Allerta precoce: riga a sé sotto il quadro (quadro.py _riga_allerta, prima si sovrapponeva al testo), cliccabile (apre il grafico di crollo_t2 con spiegazione dei due livelli); crollo_t2 rinominato «Allerta precoce». Avviso «dati fermi»: ora scatta solo dopo le 23:45 italiane (prima alle 23:00, prima del giro dei dati). daily.yml: nuovo giro alle 21:50 UTC (subito dopo la chiusura di Wall Street) oltre a 23:30 e 04:40. Nota: il tasto «Aggiorna dati» usa la chiave GitHub personale salvata sul telefono (scade: va rifatta, vedi forza.py), i giri automatici no. sw.js armor-v123.
