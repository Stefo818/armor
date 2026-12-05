# -*- coding: utf-8 -*-
"""Glossario dei dati di Armor: per ogni serie salvata in data/series una scheda semplice (cos'è, perché conta, come si legge, da dove arriva).
Formato di ogni riga di _R: id | nome semplice | gruppo | cos'è | perché conta | come si legge | fonte.
Le schede dei grafici di confronto (glossario_serie.G) hanno la precedenza; queste coprono tutti gli altri dati. Un test controlla che nessun dato resti senza spiegazione."""

FONTE_FRED = "Fed di St. Louis (archivio FRED)"
_R = """
cp|Utili delle aziende USA dopo le tasse|Credito e utili|I profitti totali delle imprese americane dopo le tasse, in miliardi di dollari all'anno.|Sono la benzina del mercato azionario: se i profitti calano a lungo, di solito calano anche i prezzi.|Sale = aziende più ricche; una discesa su 4 trimestri è un segnale di allarme.|{F}
cp_g4|Crescita dei profitti in un anno|Credito e utili|Di quanto sono cresciuti i profitti delle imprese USA rispetto a un anno prima.|Mostra se l'economia delle aziende accelera o frena.|Sopra 0% crescono; sotto 0% i profitti scendono (spesso succede prima o durante le recessioni).|Calcolato da dati {F}
cp_gdp|Profitti rispetto alla ricchezza del Paese|Credito e utili|I profitti delle imprese divisi per il prodotto interno lordo (tutto ciò che il Paese produce).|Dice quanto le aziende guadagnano su ogni dollaro prodotto: se è molto alto, è difficile che salga ancora.|Valori storicamente alti = margini già al massimo, con poco spazio per migliorare.|Calcolato da dati {F}
gdpnow|Stima in tempo reale della crescita USA (GDPNow)|Lavoro ed economia|La stima, aggiornata più volte al mese dalla Fed di Atlanta, di quanto crescerà l'economia americana nel trimestre in corso (in % annualizzata).|Il dato ufficiale arriva con settimane di ritardo: questa stima dice prima se l'economia accelera o frena.|Sopra 0% l'economia cresce; sotto 0% si contrae. Nella pagina «Segnali di fondo» è confrontata con il dato ufficiale.|{F}
gdp_real_g|Crescita ufficiale dell'economia USA|Lavoro ed economia|La crescita reale del prodotto interno lordo USA rispetto al trimestre precedente, in % annualizzata.|È il dato ufficiale con cui si misura quanto è stata precisa la stima in tempo reale.|Positivo = economia in crescita; due trimestri negativi di fila sono il segnale classico di recessione.|{F}
gdp|Ricchezza prodotta dagli USA (PIL)|Lavoro ed economia|Il valore di tutto ciò che gli Stati Uniti producono in un anno, in miliardi di dollari. Esce ogni trimestre.|È la misura più larga dello stato dell'economia e il termine di confronto per molti altri indicatori.|Sale quasi sempre; due trimestri di fila in calo sono il segnale classico di recessione.|{F}
delinq_biz|Prestiti alle imprese non pagati|Credito e banche|La quota dei prestiti alle imprese che le banche non riescono a farsi restituire in tempo.|Quando le imprese faticano a pagare, le banche stringono il credito e l'economia rallenta.|Sotto 1,5% è tranquillo; sopra 2,5% è stress.|{F}
chargeoff_biz|Prestiti alle imprese cancellati|Credito e banche|La quota di prestiti alle imprese che le banche danno ormai per persi e tolgono dal bilancio.|È la fase finale dei prestiti non pagati: sale quando i problemi di credito diventano veri.|Valori bassi e stabili = credito sano; una salita rapida = peggioramento.|{F}
delinq_cc|Carte di credito non pagate|Credito e banche|La quota di debiti su carta di credito che le famiglie non pagano in tempo.|Mostra se le famiglie sono in difficoltà: spesso peggiora prima di una frenata dei consumi.|Una salita costante è un segnale di fragilità delle famiglie.|{F}
busloans|Prestiti bancari alle imprese|Credito e banche|L'ammontare totale dei prestiti che le banche hanno concesso alle imprese.|Se le banche prestano di più, le imprese investono e assumono; se i prestiti si fermano, l'economia frena.|Sale = credito che circola; un calo è raro e preoccupante.|{F}
busloans_g6|Crescita dei prestiti alle imprese (6 mesi)|Credito e banche|Di quanto sono cresciuti i prestiti alle imprese negli ultimi sei mesi.|Mostra se il credito sta accelerando o si sta prosciugando.|Sotto 0% = credito in contrazione (segnale di allarme).|Calcolato da dati {F}
sloos|Quanto le banche stringono il credito|Credito e banche|Sondaggio della Fed ai responsabili dei prestiti: quante banche, al netto, rendono più difficile ottenere un prestito alle imprese.|È uno dei segnali più affidabili in anticipo sulle recessioni, perché nasce da chi decide i prestiti.|Sopra 0 = più banche stringono che allentano; sopra 40 è stress forte.|{F}
sloos_piccole|Banche che stringono i prestiti alle piccole imprese|Credito e banche|Sondaggio della Fed ai responsabili dei prestiti: quante banche, al netto, rendono più difficile ottenere un prestito alle piccole imprese.|Le piccole imprese sentono per prime la stretta del credito: se per loro i prestiti diventano difficili, l'economia rallenta.|Sopra 0 = più banche stringono che allentano; più sale, più è difficile ottenere un prestito.|{F}
sloos_carte|Banche che stringono sulle carte di credito|Credito e banche|Sondaggio della Fed: quante banche, al netto, rendono più difficile ottenere o usare una carta di credito.|Mostra se le banche si fidano meno delle famiglie, e quindi quanto credito resta per i consumi.|Sopra 0 = più banche stringono che allentano.|{F}
delinq_mut|Mutui non pagati|Credito e banche|La quota dei mutui per la casa che le famiglie americane non pagano in tempo.|È un segnale di fatica delle famiglie: sale quando i tassi, la disoccupazione o i prezzi delle case mettono sotto pressione.|Una salita costante è un segnale di fragilità delle famiglie.|{F}
tdsp|Quota del reddito che va a pagare debiti|Credito e banche|La parte del reddito delle famiglie americane che ogni anno serve a pagare rate di mutui, prestiti e carte.|Se è alta, le famiglie hanno meno soldi liberi da spendere o investire e sono più esposte a un imprevisto.|Più alta = più peso dei debiti sul bilancio familiare.|{F}
psavert|Risparmio sul reddito|Famiglie e consumi|La quota del reddito che le famiglie americane riescono a mettere da parte invece di spenderla.|Un risparmio basso significa meno cuscinetto per affrontare tempi difficili e meno soldi per investire.|Più basso = famiglie con meno margine.|{F}
mortgage30|Tasso dei mutui a 30 anni|Famiglie e consumi|Il tasso medio che le banche americane chiedono per un mutuo a tasso fisso di 30 anni.|Se sale in fretta, comprare casa costa di più e le famiglie hanno meno soldi per altro; sale anche il costo del denaro in generale.|Più alto o in salita rapida = più pressione sulle famiglie.|{F}
credit_ratio|Debito privato rispetto alla ricchezza|Credito e banche|Il debito totale di famiglie e imprese diviso per il prodotto interno lordo.|Un debito che cresce più dell'economia è una fonte di rischio nel lungo periodo.|Quando sale troppo sopra il suo andamento abituale, il rischio di crisi cresce.|Calcolato da dati {F}
nfci_credit|Condizioni finanziarie: parte credito|Credito e banche|La componente «credito» dell'indice delle condizioni finanziarie della Fed di Chicago.|Dice se prestare e farsi prestare è facile o difficile.|Sotto 0 = condizioni più facili del solito; sopra 0 = più strette.|Fed di Chicago tramite {F}
nfci_leverage|Condizioni finanziarie: parte debito|Credito e banche|La componente «indebitamento» dell'indice delle condizioni finanziarie della Fed di Chicago.|Misura quanto debito c'è nel sistema e quanto costa.|Sotto 0 = poco stress; sopra 0 = più tensione.|Fed di Chicago tramite {F}
nfci_risk|Condizioni finanziarie: parte rischio|Credito e banche|La componente «rischio» dell'indice delle condizioni finanziarie della Fed di Chicago (paura, volatilità, differenze di rendimento).|Si muove in fretta quando i mercati si spaventano.|Sopra 0 = il mercato chiede più premio per il rischio.|Fed di Chicago tramite {F}
anfci|Condizioni finanziarie corrette|Credito e banche|Come l'indice delle condizioni finanziarie di Chicago, ma tolta la parte spiegata dall'andamento dell'economia.|Isola lo stress che viene dai mercati e non dall'economia.|Sopra 0 = condizioni più strette del normale.|Fed di Chicago tramite {F}
kcfsi|Stress finanziario (Kansas City)|Credito e banche|Indice della Fed di Kansas City che riassume 11 misure di stress dei mercati finanziari.|Dà un secondo parere sullo stress dei mercati, costruito in modo diverso dagli altri.|Sopra 0 = stress superiore alla media; sopra 1 è elevato.|Fed di Kansas City tramite {F}
stlfsi|Stress finanziario (St. Louis)|Credito e banche|Indice della Fed di St. Louis che riassume 18 misure di stress (tassi, differenze di rendimento, paura).|Un altro termometro dello stress: serve a confermare o smentire gli altri.|Sotto 0 = stress sotto la media; sopra 0 = sopra la media.|{F}
ciss|Stress sistemico in Europa|Credito e banche|Indice della banca centrale europea sullo stress del sistema finanziario europeo (da 0 a 1).|Se l'Europa è in tensione, di solito lo sentono anche gli altri mercati e il VWCE.|Sotto 0,2 calmo; sopra 0,4 tensione; sopra 0,6 crisi.|Banca centrale europea
hyg|Obbligazioni aziendali rischiose (prezzo)|Mercati e fondi|Prezzo di un fondo che compra debito di imprese con bilanci più fragili.|Quando gli investitori hanno paura, vendono questo debito prima delle azioni.|In calo mentre le azioni salgono = cattivo segnale.|Yahoo Finance
ief|Titoli di Stato USA a medio termine (prezzo)|Mercati e fondi|Prezzo di un fondo di titoli di Stato americani a 7-10 anni.|È il rifugio classico: sale quando i tassi scendono o quando c'è paura.|Sale = tassi in calo o fuga verso la sicurezza.|Yahoo Finance
rel_credito|Rischio nel credito aziendale|Mercati e fondi|Rapporto tra obbligazioni aziendali rischiose e titoli di Stato.|Se scende, gli investitori preferiscono la sicurezza: spesso anticipa i cali delle azioni.|Sale = voglia di rischio; scende = prudenza.|Calcolato da Yahoo Finance
core_cpi|Prezzi al consumo senza cibo ed energia|Inflazione e prezzi|L'indice dei prezzi che pagano le famiglie, escluse le voci che cambiano di più (cibo ed energia).|Mostra l'inflazione «di fondo», quella che la banca centrale combatte con i tassi.|Si guarda la variazione in un anno: 2% è l'obiettivo, sopra 3% è alta.|{F}
core_yoy|Inflazione di fondo in un anno|Inflazione e prezzi|Di quanto sono saliti in un anno i prezzi al consumo senza cibo ed energia.|È il numero che più influenza le decisioni sui tassi.|Intorno a 2% = normale; sopra 3% = alta; in calo = la banca centrale può respirare.|Calcolato da dati {F}
core_pce|Spese delle famiglie senza cibo ed energia|Inflazione e prezzi|L'indice dei prezzi delle spese delle famiglie, escluse le voci instabili: è quello che preferisce la Fed.|La Fed lo usa per decidere i tassi, quindi muove i mercati.|Obiettivo 2% in un anno; sopra è troppo caldo.|{F}
core_pce_yoy|Inflazione preferita dalla Fed|Inflazione e prezzi|Di quanto sono saliti in un anno i prezzi delle spese delle famiglie, senza cibo ed energia.|È il numero che la Fed guarda per decidere se alzare o abbassare i tassi.|2% = obiettivo; sopra 2,5% la Fed resta prudente.|Calcolato da dati {F}
cpi|Prezzi al consumo|Inflazione e prezzi|L'indice generale dei prezzi che pagano le famiglie americane (corretto per le stagioni).|È il misuratore classico dell'inflazione.|Si guarda la variazione in un anno (vedi «inflazione in un anno»).|{F}
cpi_nsa|Prezzi al consumo (senza correzione stagionale)|Inflazione e prezzi|Lo stesso indice dei prezzi al consumo ma senza correzioni: permette di andare molto indietro nel tempo.|Serve a confrontare l'inflazione di oggi con quella di decenni fa.|Va letto come variazione in un anno.|{F}
cpi_yoy|Inflazione in un anno|Inflazione e prezzi|Di quanto sono saliti i prezzi al consumo rispetto a 12 mesi prima.|È il numero che si legge nei titoli dei giornali.|2% = obiettivo; sopra 4% = inflazione alta; sotto 0% = prezzi in calo.|Calcolato da dati {F}
cpi_yoy_lungo|Inflazione in un anno (storia lunga)|Inflazione e prezzi|L'inflazione in un anno calcolata sull'indice senza correzioni, con storia più lunga.|Permette di confrontare epoche diverse (anni '70, anni 2000, oggi).|Come l'inflazione in un anno.|Calcolato da dati {F}
infl_acc|Inflazione che accelera o frena|Inflazione e prezzi|Di quanto è cambiata l'inflazione in un anno rispetto a sei mesi fa.|Una inflazione che accelera spinge la banca centrale ad alzare i tassi, e questo pesa sulle azioni.|Sopra 0 = sta accelerando; sotto 0 = sta rallentando.|Calcolato da dati {F}
infl5y5y|Inflazione attesa tra 5 anni, per 5 anni|Inflazione e prezzi|L'inflazione che i mercati si aspettano nel lungo periodo, dedotta dai prezzi delle obbligazioni.|Dice se gli investitori credono che l'inflazione resterà sotto controllo.|Intorno a 2-2,5% = fiducia; sopra 3% = timore di inflazione fuori controllo.|{F}
be10y|Inflazione attesa a 10 anni|Inflazione e prezzi|L'inflazione che il mercato si aspetta nei prossimi dieci anni, dedotta dai titoli di Stato.|Mostra le aspettative degli investitori, che influenzano i tassi.|Intorno a 2-2,5% = normale.|{F}
real_ff|Tasso della Fed al netto dell'inflazione|Tassi e obbligazioni|Il tasso deciso dalla Fed meno l'inflazione di fondo.|Dice se la politica della Fed frena davvero l'economia o la sostiene.|Sopra 1% = politica restrittiva; vicino a 0 o sotto = favorevole alla crescita.|Calcolato da dati {F}
fedfunds|Tasso della Fed|Tassi e obbligazioni|Il tasso di interesse di riferimento fissato dalla banca centrale americana.|Quando sale, prestiti e mutui costano di più e le azioni tendono a soffrire; quando scende, il contrario.|Conta la direzione: tassi in salita rapida sono un rischio, tassi in calo sono un sostegno.|{F}
tb3ms|Tasso a 3 mesi|Tassi e obbligazioni|Il rendimento dei titoli di Stato americani a 3 mesi.|Segue da vicino le decisioni della Fed e serve per misurare la curva dei tassi.|Se supera il tasso a 10 anni, la curva è invertita (segnale classico di recessione).|{F}
dgs2|Tasso a 2 anni|Tassi e obbligazioni|Il rendimento dei titoli di Stato americani a 2 anni.|Riflette ciò che il mercato si aspetta dalla Fed nei prossimi due anni.|Sopra il tasso a 10 anni = curva invertita.|{F}
gs10_m|Tasso a 10 anni (storia lunga)|Tassi e obbligazioni|Il rendimento mensile dei titoli di Stato USA a 10 anni, con storia molto lunga.|Permette di confrontare i tassi di oggi con quelli di decenni fa.|Conta il livello e la velocità di salita.|{F}
gs10_shiller|Tasso a 10 anni (dati di Shiller)|Tassi e obbligazioni|Il rendimento dei titoli di Stato USA a 10 anni dal 1871, raccolto dall'economista Robert Shiller.|Serve a confrontare valutazioni e tassi su oltre 150 anni.|Come il tasso a 10 anni.|Dati di Robert Shiller (Università di Yale)
curve_lunga|Curva dei tassi (storia lunga)|Tassi e obbligazioni|Differenza tra il tasso a 10 anni e quello a 3 mesi, calcolata su una storia molto lunga.|Quando diventa negativa (curva invertita) ha quasi sempre preceduto una recessione.|Sotto 0 = curva invertita (allarme); sopra 1 = normale.|Calcolato da dati {F}
baa_m|Tasso delle obbligazioni aziendali buone|Tassi e obbligazioni|Il rendimento medio delle obbligazioni di aziende con rating medio-buono (Baa).|Mostra quanto costa alle imprese farsi prestare soldi.|Un aumento rapido = il credito si sta irrigidendo.|{F}
aaa_m|Tasso delle obbligazioni aziendali migliori|Tassi e obbligazioni|Il rendimento medio delle obbligazioni delle imprese più solide (Aaa).|È il tasso a cui si finanziano le aziende più sicure; serve da riferimento.|Il divario con le Baa è il «premio per il rischio».|{F}
baa_lungo|Premio per il rischio aziendale (storia lunga)|Tassi e obbligazioni|La differenza tra il rendimento delle obbligazioni aziendali Baa e quello dei titoli di Stato a 10 anni.|Quando si allarga, gli investitori chiedono più guadagno per accettare il rischio: è paura.|Sotto 2% tranquillo; sopra 3% tensione; sopra 5% crisi.|Calcolato da dati {F}
usd_broad|Dollaro contro tutte le valute|Mercati e fondi|Valore del dollaro contro le valute dei principali partner commerciali degli USA.|Un dollaro molto forte mette sotto pressione le economie emergenti e le materie prime.|Sale = dollaro più forte.|{F}
dexuseu|Cambio euro-dollaro (storico)|Mercati e fondi|Quanti dollari servono per un euro, serie ufficiale giornaliera.|VWCE è in euro ma investe in dollari: il cambio cambia il tuo rendimento.|Euro che sale = VWCE vale meno in euro rispetto all'S&P 500 in dollari.|{F}
cfnai|Indice dell'attività economica USA|Lavoro ed economia|Indice della Fed di Chicago che riassume 85 dati sull'economia reale (produzione, lavoro, consumi).|Una sola cifra per capire se l'economia va sopra o sotto il suo ritmo normale.|Sopra 0 = sopra la media; sotto −0,7 = di solito recessione.|Fed di Chicago tramite {F}
sahm|Regola di Sahm (disoccupazione)|Lavoro ed economia|Misura quanto la disoccupazione degli ultimi tre mesi è salita rispetto al minimo dell'ultimo anno.|Quando supera 0,5 punti, una recessione è quasi sempre già iniziata.|Sotto 0,3 tranquillo; sopra 0,5 allarme.|Calcolato da dati {F}
sahm_rt|Regola di Sahm (in tempo reale)|Lavoro ed economia|La regola di Sahm calcolata in tempo reale dalla Fed, con gli ultimi dati sulla disoccupazione.|È il segnale di recessione più semplice e rapido.|Sopra 0,5 = recessione probabile.|{F}
unrate|Disoccupazione USA|Lavoro ed economia|La percentuale di persone che cercano lavoro e non lo trovano.|Una salita rapida segnala che l'economia sta frenando.|Sotto 4-5% è un mercato del lavoro forte; una salita di 0,5 punti in pochi mesi è un campanello d'allarme.|{F}
payems|Posti di lavoro USA|Lavoro ed economia|Il numero totale di lavoratori dipendenti non agricoli, in migliaia.|Mostra se le imprese assumono: è il dato che fa muovere i mercati il primo venerdì del mese.|Sale = si assume; un calo vero è raro e segnala recessione.|{F}
icsa|Nuove richieste di sussidio di disoccupazione|Lavoro ed economia|Quante persone hanno chiesto per la prima volta il sussidio nella settimana.|È il dato sul lavoro più rapido: esce ogni settimana.|Sotto 250.000 tranquillo; sopra 300.000 e in salita = il lavoro si indebolisce.|{F}
ccsa|Persone che ricevono il sussidio|Lavoro ed economia|Quante persone ricevono il sussidio di disoccupazione in questa settimana.|Mostra quanto è difficile trovare lavoro dopo averlo perso.|Una salita continua segnala un mercato del lavoro in difficoltà.|{F}
ccsa_yoy|Persone con sussidio: variazione in un anno|Lavoro ed economia|Di quanto è cambiato in un anno il numero di persone che ricevono il sussidio.|Fa risaltare la direzione, togliendo le oscillazioni stagionali.|Sopra +15% = peggioramento netto; sopra +25% = tipico delle recessioni.|Calcolato da dati {F}
claims_up|Richieste di sussidio in aumento|Lavoro ed economia|Di quanto sono salite le richieste di sussidio rispetto al minimo recente.|Segnala presto un'inversione del mercato del lavoro.|Sopra +15% = attenzione; sopra +25% = allarme.|Calcolato da dati {F}
permit|Permessi per costruire case|Lavoro ed economia|Quanti permessi di costruzione per case nuove sono stati rilasciati (in migliaia, su base annua).|L'edilizia è uno dei primi settori a rallentare quando i tassi salgono.|Un calo marcato su un anno precede spesso rallentamenti dell'economia.|{F}
permit_yoy|Permessi per costruire: variazione in un anno|Lavoro ed economia|Di quanto sono cambiati in un anno i permessi per costruire case.|Fa risaltare la direzione dell'edilizia.|Sotto −15% = segnale di frenata.|Calcolato da dati {F}
isratio|Scorte rispetto alle vendite|Lavoro ed economia|Quanto magazzino hanno le imprese rispetto a ciò che vendono.|Se le scorte crescono più delle vendite, le imprese presto taglieranno la produzione.|Sale = magazzini pieni (rischio di rallentamento).|{F}
usrec|Recessioni ufficiali USA|Lavoro ed economia|Un indicatore 0/1: vale 1 nei mesi che gli esperti hanno dichiarato di recessione.|Serve a confrontare i dati con i periodi di recessione reali.|1 = recessione, 0 = no. Viene stabilito con mesi di ritardo.|{F}
recprob|Probabilità di recessione|Lavoro ed economia|La probabilità di recessione stimata dalla Fed di New York dalla curva dei tassi.|Riassume in un numero il segnale della curva dei tassi.|Sotto 20% bassa; sopra 40% alta; sopra 60% quasi certa.|Fed di New York tramite {F}
indpro|Produzione industriale|Lavoro ed economia|Quanto producono fabbriche, miniere e centrali elettriche degli USA (indice).|Mostra se l'economia «fisica» sta girando.|Sale = si produce di più; calo prolungato = recessione.|{F}
indpro_g12|Produzione industriale: variazione in un anno|Lavoro ed economia|Di quanto è cambiata in un anno la produzione industriale.|Fa risaltare la direzione del ciclo industriale.|Sotto 0% = produzione in calo.|Calcolato da dati {F}
neworder|Ordini di macchinari alle fabbriche|Lavoro ed economia|Gli ordini di macchinari e attrezzature per le imprese (esclusi difesa e aerei).|Quando le imprese ordinano macchinari, si aspettano di vendere di più.|Un calo di più mesi = frenata degli investimenti in arrivo.|{F}
dgorder|Ordini di beni durevoli|Lavoro ed economia|Gli ordini di beni che durano anni (macchinari, auto, elettrodomestici).|Le imprese li ordinano solo se sono fiduciose.|Un calo prolungato = fiducia in calo.|{F}
retail|Vendite al dettaglio|Lavoro ed economia|Quanto spendono i consumatori americani nei negozi (e online).|I consumi sono circa due terzi dell'economia USA.|Sale = consumi forti; un calo è un segnale di debolezza.|{F}
umcsent|Fiducia dei consumatori|Lavoro ed economia|Il sondaggio dell'Università del Michigan: quanto le famiglie sono fiduciose nell'economia.|Famiglie preoccupate spendono meno.|Sotto 60 = fiducia molto bassa; sopra 90 = alta.|Università del Michigan tramite {F}
empire|Indice delle fabbriche di New York|Lavoro ed economia|Sondaggio mensile della Fed di New York alle fabbriche dello Stato: nuovi ordini, occupazione, prezzi.|Esce presto nel mese e anticipa i dati nazionali.|Sopra 0 = espansione; sotto 0 = contrazione.|Fed di New York tramite {F}
philly|Indice delle fabbriche di Filadelfia|Lavoro ed economia|Sondaggio mensile della Fed di Filadelfia alle fabbriche della sua zona.|Un secondo termometro rapido dell'industria.|Sopra 0 = espansione; sotto 0 = contrazione.|Fed di Filadelfia tramite {F}
m2|Quantità di moneta|Soldi della Fed e liquidità|La somma di contanti, conti correnti e depositi che le famiglie possono usare facilmente.|Più moneta in circolazione di solito aiuta gli asset rischiosi.|Sale = più liquidità; un calo in un anno è raro e di solito si accompagna a stress.|{F}
m2_yoy|Quantità di moneta: variazione in un anno|Soldi della Fed e liquidità|Di quanto è cambiata in un anno la quantità di moneta.|Mostra se la liquidità del sistema sta aumentando o si sta restringendo.|Sotto 0% = liquidità in contrazione (raro, di solito negativo per le azioni).|Calcolato da dati {F}
walcl|Bilancio della Fed|Soldi della Fed e liquidità|Il totale di ciò che la Fed possiede (titoli di Stato e altro).|Quando la Fed compra titoli immette soldi nel sistema; quando li lascia scadere li toglie.|Sale = più liquidità; scende = la Fed ritira liquidità.|{F}
tga|Conto del Tesoro presso la Fed|Soldi della Fed e liquidità|I soldi che il governo americano tiene sul suo conto alla Fed.|Quando il Tesoro li incassa, toglie liquidità al mercato; quando li spende, la rimette.|Sale = liquidità sottratta ai mercati.|{F}
rrp|Soldi parcheggiati alla Fed|Soldi della Fed e liquidità|I soldi che fondi e banche lasciano da un giorno all'altro alla Fed in cambio di un piccolo interesse (reverse repo).|Sono liquidità ferma: quando scendono, soldi tornano nel mercato.|Scende = liquidità che torna in circolo.|{F}
wresbal|Riserve delle banche alla Fed|Soldi della Fed e liquidità|I soldi che le banche tengono presso la Fed.|Se scendono troppo, le banche hanno meno margine e il credito si irrigidisce.|Un calo rapido è un segnale di attenzione.|{F}
net_liq|Liquidità netta della Fed|Soldi della Fed e liquidità|Bilancio della Fed meno conto del Tesoro e soldi parcheggiati: la liquidità che arriva davvero ai mercati.|Molti operatori la seguono perché sale e scende insieme alle azioni.|Sale = vento a favore; scende = vento contrario.|Calcolato da dati {F}
net_liq_13w|Liquidità netta: variazione in 3 mesi|Soldi della Fed e liquidità|Di quanto è cambiata la liquidità netta della Fed in 13 settimane.|Mostra la direzione recente della liquidità.|Sopra 0 = liquidità in aumento; sotto 0 = in calo.|Calcolato da dati {F}
mmf_assets|Soldi nei fondi monetari|Soldi della Fed e liquidità|Quanti soldi ci sono nei fondi monetari (conti ad alta liquidità).|Se è altissimo, c'è molta cassa pronta a tornare sui mercati, ma anche molta prudenza.|Sale = prudenza degli investitori.|{F}
margin_debt|Debito per comprare azioni|Soldi della Fed e liquidità|I soldi presi in prestito dagli investitori per comprare azioni (debito a margine).|Quando il mercato cala, chi ha comprato a debito è costretto a vendere e peggiora la discesa.|Valori record dopo un lungo rialzo = rischio di vendite forzate.|Associazione degli operatori finanziari USA (FINRA)
margin_yoy|Debito per azioni: variazione in un anno|Soldi della Fed e liquidità|Di quanto è cambiato in un anno il debito per comprare azioni.|Una crescita molto rapida segnala euforia.|Sopra +30% = euforia; in calo = prudenza.|Calcolato da FINRA
equity_value|Valore di tutte le azioni USA|Valutazioni e utili|Il valore totale delle azioni delle aziende americane, calcolato dalla Fed.|Diviso per il prodotto interno lordo dà l'«indicatore Buffett».|Sale con il mercato.|{F}
pe_trailing|Prezzo/utili dell'S&P 500 (utili passati)|Valutazioni e utili|Quanto si paga l'S&P 500 per ogni dollaro di utili degli ultimi 12 mesi.|È il metro più semplice per dire se il mercato è caro.|Sotto 15 economico; 15-22 normale; sopra 25 caro.|Calcolato da dati di mercato
cape|Prezzo/utili corretto per il ciclo (CAPE)|Valutazioni e utili|Il prezzo dell'S&P 500 diviso per gli utili medi degli ultimi 10 anni, corretti per l'inflazione.|Toglie l'effetto di un singolo anno eccezionale e mostra se il mercato è davvero caro.|Sopra 30 = molto caro: in passato ha dato rendimenti futuri più bassi.|Dati di Robert Shiller (Università di Yale)
price_shiller|Prezzo dell'S&P 500 (dati di Shiller)|Valutazioni e utili|L'indice dell'S&P 500 dal 1871, dai dati dell'economista Robert Shiller.|Serve a studiare il mercato su più di 150 anni.|Va letto come grafico a lungo termine.|Dati di Robert Shiller (Università di Yale)
earn_shiller|Utili dell'S&P 500 (dati di Shiller)|Valutazioni e utili|Gli utili per azione dell'S&P 500 dal 1871.|Insieme al prezzo permette di calcolare le valutazioni storiche.|Sale nel lungo periodo; cala nelle recessioni.|Dati di Robert Shiller (Università di Yale)
div_shiller|Dividendi dell'S&P 500 (dati di Shiller)|Valutazioni e utili|I dividendi per azione pagati dall'S&P 500 dal 1871.|I dividendi sono la parte più stabile del rendimento delle azioni.|Più stabili degli utili.|Dati di Robert Shiller (Università di Yale)
cpi_shiller|Prezzi al consumo (dati di Shiller)|Valutazioni e utili|L'indice dei prezzi al consumo USA dal 1871 usato da Shiller per correggere i dati per l'inflazione.|Serve a confrontare i valori di epoche diverse.|Va letto come variazione nel tempo.|Dati di Robert Shiller (Università di Yale)
eps_sp|Utili dell'S&P 500 (stima)|Valutazioni e utili|Gli utili per azione dell'S&P 500 ricavati dal prezzo diviso per il prezzo/utili.|Sono la base dei calcoli di crescita degli utili.|Sale = aziende che guadagnano di più.|Calcolato da dati di mercato
eps_g12|Crescita degli utili in un anno|Valutazioni e utili|Di quanto sono cambiati in un anno gli utili dell'S&P 500.|Utili in calo sono il principale motivo per cui le Borse scendono davvero.|Sotto 0% = utili in calo; sotto −10% = allarme.|Calcolato da dati di mercato
eps_g3|Crescita degli utili in 3 mesi|Valutazioni e utili|Di quanto sono cambiati negli ultimi tre mesi gli utili dell'S&P 500.|Mostra la direzione recente degli utili.|Sotto 0% = utili in rallentamento.|Calcolato da dati di mercato
sales_g12|Crescita dei ricavi in un anno|Valutazioni e utili|Di quanto sono cambiati in un anno i ricavi (le vendite) dell'S&P 500.|I ricavi sono più difficili da truccare degli utili.|Sotto 0% = vendite in calo.|Calcolato da dati di mercato
margin_sp|Margini di profitto dell'S&P 500|Valutazioni e utili|Quanta parte dei ricavi diventa utile.|Margini molto alti tendono a tornare verso la media.|Sopra il livello abituale = poco spazio per migliorare.|Calcolato da dati di mercato
fwd_growth|Crescita attesa degli utili|Valutazioni e utili|La crescita degli utili dei prossimi anni stimata dagli analisti, media sulle grandi aziende.|Mostra l'ottimismo degli analisti.|Stime molto alte sono più facili da deludere.|Yahoo Finance (stime degli analisti)
aaii_bull|Piccoli investitori rialzisti|Ampiezza e sentimento|La percentuale di piccoli investitori americani che, nel sondaggio settimanale dell'associazione degli investitori individuali (AAII), si aspetta mercati in rialzo.|È un indicatore «contrario»: troppo ottimismo spesso precede delusioni.|Sopra 50% = ottimismo eccessivo; sotto 25% = pessimismo estremo.|Sondaggio AAII (scaricato a mano)
aaii_bear|Piccoli investitori ribassisti|Ampiezza e sentimento|La percentuale di piccoli investitori americani che, nel sondaggio settimanale AAII, si aspetta mercati in calo.|Troppo pessimismo spesso coincide con i minimi di mercato.|Sopra 45% = pessimismo estremo (spesso un'occasione); sotto 25% = poca paura.|Sondaggio AAII (scaricato a mano)
rev_breadth|Analisti che alzano le stime|Ampiezza e sentimento|Quanti analisti stanno alzando le stime sugli utili e quanti le stanno abbassando.|Le revisioni delle stime anticipano gli utili reali.|Sopra 0 = più rialzi che ribassi; sotto 0 = peggioramento.|Yahoo Finance (stime degli analisti)
top_pe|Prezzo/utili dei 30 colossi|Valutazioni e utili|Il prezzo/utili calcolato sulle 30 aziende più grandi, pesate per valore.|Sono loro a guidare l'indice: se sono care, lo è anche il mercato.|Sopra 30 = molto caro.|Yahoo Finance
top_ps|Prezzo/vendite dei 30 colossi|Valutazioni e utili|Quanto si paga ogni dollaro di vendite delle 30 aziende più grandi.|Funziona anche quando gli utili sono distorti.|Sopra 5 = molto caro.|Yahoo Finance
top_fcf_yield|Cassa libera dei 30 colossi|Valutazioni e utili|La cassa che le 30 aziende più grandi generano, divisa per il loro valore di mercato.|Più è alta, più il prezzo è «giustificato» da soldi veri.|Sotto 3% = prezzi alti; sopra 5% = interessante.|Yahoo Finance
ai_capex_ocf|Investimenti in intelligenza artificiale|Valutazioni e utili|Quanto spendono le grandi aziende tecnologiche in investimenti rispetto alla cassa che generano.|Se spendono più di quanto incassano, il boom dell'intelligenza artificiale si regge sul debito.|Vicino o sopra 1 = investimenti pari alla cassa generata (rischio).|Bilanci delle aziende tramite Yahoo Finance
val_pe_sp500|Prezzo/utili S&P 500 (oggi)|Valutazioni e utili|Quanto si paga oggi l'S&P 500 per ogni dollaro di utili, salvato ogni giorno.|Dà la valutazione del mercato USA di oggi.|Sopra 25 = caro.|Yahoo Finance
val_pe_ndx|Prezzo/utili Nasdaq 100 (oggi)|Valutazioni e utili|Quanto si paga oggi il Nasdaq 100 per ogni dollaro di utili, salvato ogni giorno.|Il Nasdaq 100 raccoglie le grandi aziende tecnologiche.|Sopra 30 = molto caro.|Yahoo Finance
val_pe_vwce|Prezzo/utili VWCE (oggi)|Valutazioni e utili|Quanto si paga oggi il mondo (come il VWCE) per ogni dollaro di utili.|È la valutazione del tuo investimento.|Sopra 22 = caro rispetto alla storia recente.|Yahoo Finance
val_ps_sp500|Prezzo/vendite S&P 500 (oggi)|Valutazioni e utili|Quanto si paga oggi l'S&P 500 per ogni dollaro di vendite.|Meno influenzato dalle voci contabili.|Sopra 3 = alto.|Yahoo Finance
val_ps_ndx|Prezzo/vendite Nasdaq 100 (oggi)|Valutazioni e utili|Quanto si paga oggi il Nasdaq 100 per ogni dollaro di vendite.|Mostra se la tecnologia è cara anche sulle vendite.|Sopra 6 = alto.|Yahoo Finance
val_ps_vwce|Prezzo/vendite VWCE (oggi)|Valutazioni e utili|Quanto si paga oggi il mondo per ogni dollaro di vendite.|Valutazione semplice del tuo investimento.|Sopra 2,5 = alto.|Yahoo Finance
vix3m|Paura a 3 mesi|Paura e opzioni|L'indice della paura sui prossimi 3 mesi (come il VIX, ma più lontano nel tempo).|Confrontato con il VIX normale mostra se la paura è di breve o di lungo periodo.|Se è più basso del VIX = paura immediata (di solito vicino a un picco di stress).|CBOE
vix6m|Paura a 6 mesi|Paura e opzioni|L'indice della paura sui prossimi 6 mesi.|Completa la curva della paura.|Confrontato con il VIX normale: in tempi calmi è più alto.|CBOE
vix1y|Paura a 1 anno|Paura e opzioni|L'indice della paura sui prossimi 12 mesi.|Completa la curva della paura sul lungo periodo: mostra se il timore è passeggero o duraturo.|Confrontato con il VIX normale: in tempi calmi è più alto; se scende sotto, la paura è immediata e non di fondo.|CBOE (Yahoo Finance)
vix9d|Paura a 9 giorni|Paura e opzioni|L'indice della paura sui prossimi 9 giorni.|È il termometro più rapido: si muove prima del VIX.|Sopra il VIX = tensione immediata.|CBOE
pput|Indice con assicurazione contro i cali|Paura e opzioni|Indice di una strategia che tiene l'S&P 500 e compra ogni mese un'assicurazione contro i cali del 5% o più (opzioni put).|Il confronto con l'S&P 500 mostra quanto costa e quanto rende proteggersi.|Sale meno dell'S&P 500 nei rialzi, perde meno nei cali.|CBOE
putcall_cboe|Rapporto tra assicurazioni e scommesse al rialzo|Ampiezza e sentimento|Quante opzioni di vendita (assicurazioni contro il calo) vengono comprate rispetto a quelle di acquisto.|Sopra 1 vuol dire che molti si proteggono: paura, ma spesso vicino ai minimi.|Sotto 0,7 = euforia; sopra 1 = paura.|CBOE
fear_greed|Paura e avidità|Ampiezza e sentimento|Un indice da 0 a 100 che riassume sette misure del clima del mercato.|Estremi opposti: tanta paura spesso è un'occasione, tanta avidità è un segnale di prudenza.|Sotto 25 paura estrema; 25-45 paura; 45-55 neutro; 55-75 avidità; sopra 75 avidità estrema.|CNN
breadth50|Titoli sopra la media a 50 giorni|Ampiezza e sentimento|La percentuale di titoli dell'S&P 500 che sono sopra la loro media degli ultimi 50 giorni.|Mostra se il rialzo è diffuso o se lo portano pochi titoli.|Sopra 70 = molto diffuso; sotto 30 = molto debole.|Calcolato da Yahoo Finance
nh_nl|Nuovi massimi meno nuovi minimi|Ampiezza e sentimento|Quanti titoli fanno un nuovo massimo annuale meno quanti fanno un nuovo minimo, in percentuale.|Un mercato sano ha molti titoli che fanno nuovi massimi.|Sopra 0 = più massimi che minimi; sotto 0 = il contrario.|Calcolato da Yahoo Finance
cot_lev_net|Posizioni dei fondi speculativi|Posizioni dei grandi|La differenza tra scommesse al rialzo e al ribasso dei fondi speculativi sui futures dell'S&P 500.|Quando i fondi speculativi sono tutti da una parte, un'inversione può far male.|Valori estremi (molto lunghi o molto corti) = affollamento.|Commissione USA sui futures (CFTC)
cot_am_net|Posizioni dei grandi investitori|Posizioni dei grandi|La posizione netta dei grandi gestori (fondi pensione, assicurazioni) sui futures dell'S&P 500.|Mostra cosa fanno gli investitori di lungo periodo.|Valori molto alti = molto ottimismo.|Commissione USA sui futures (CFTC)
cot_dealer_net|Posizioni delle banche di mercato|Posizioni dei grandi|La posizione netta delle banche che fanno da controparte sul mercato dei futures.|Spesso è l'opposto dei fondi speculativi.|Si legge insieme alle altre due posizioni.|Commissione USA sui futures (CFTC)
epu|Incertezza sulle politiche economiche|Geopolitica e incertezza|Un indice basato sulla frequenza con cui i giornali USA parlano di incertezza economica e politica.|Alta incertezza frena investimenti e assunzioni.|Sale quando ci sono elezioni, dazi, crisi.|Indice di Baker, Bloom e Davis
gpr|Rischio geopolitico|Geopolitica e incertezza|Un indice che conta quanti articoli di giornale parlano di guerre e tensioni internazionali.|Guerre e tensioni fanno salire petrolio e paura.|Sale nei picchi di crisi (guerre, attentati).|Indice di Caldara e Iacoviello
gpr_act|Rischio geopolitico: atti|Geopolitica e incertezza|La parte dell'indice geopolitico che riguarda atti già avvenuti (guerre iniziate, attacchi).|Distingue i fatti dalle minacce.|Sale quando le tensioni diventano fatti.|Indice di Caldara e Iacoviello
gpr_threat|Rischio geopolitico: minacce|Geopolitica e incertezza|La parte dell'indice geopolitico che riguarda minacce e tensioni, non ancora fatti.|Le minacce muovono i mercati prima dei fatti.|Sale quando aumentano le tensioni.|Indice di Caldara e Iacoviello
spy|Fondo sull'S&P 500 (prezzo)|Mercati e fondi|Il prezzo del fondo più grande al mondo che replica l'S&P 500.|Serve da confronto per tanti rapporti tra mercati.|Segue l'S&P 500.|Yahoo Finance
vt|Fondo sul mondo intero (prezzo)|Mercati e fondi|Il prezzo di un fondo che replica lo stesso indice mondiale del VWCE, ma in dollari.|È il modo di seguire il VWCE anche quando la sua Borsa è chiusa.|Segue il VWCE (in dollari).|Yahoo Finance
vwce_de|Prezzo VWCE (Xetra)|Mercati e fondi|Il prezzo del VWCE sulla Borsa tedesca di Francoforte (Xetra).|È una delle sedi dove il VWCE viene scambiato.|Può differire di poco dal prezzo italiano.|Yahoo Finance
vwce_ls|Prezzo VWCE (Londra, quotazione online)|Mercati e fondi|Il prezzo del VWCE sul mercato online LS Exchange, aperto anche la sera.|È il prezzo più aggiornato anche fuori dagli orari di Borsa.|Segue il VWCE.|Yahoo Finance
stoxx50|Le 50 maggiori aziende europee|Mercati e fondi|L'indice Euro Stoxx 50: le 50 maggiori aziende dell'area euro.|Misura la salute della Borsa europea.|Va confrontato con l'S&P 500.|Yahoo Finance
sp_open|S&P 500: prezzo di apertura|Dati tecnici di base|Il livello a cui apre l'S&P 500 ogni giorno.|Serve per calcolare le oscillazioni dentro la giornata.|Dato di base: da solo dice poco.|Yahoo Finance
sp_high|S&P 500: massimo del giorno|Dati tecnici di base|Il livello più alto raggiunto dall'S&P 500 nel giorno.|Serve per calcolare la volatilità e la distanza dai massimi.|Dato di base.|Yahoo Finance
sp_low|S&P 500: minimo del giorno|Dati tecnici di base|Il livello più basso toccato dall'S&P 500 nel giorno.|Serve per misurare l'ampiezza dei movimenti.|Dato di base.|Yahoo Finance
sp_vol|S&P 500: volumi scambiati|Dati tecnici di base|Quante azioni (o quanto valore) si scambiano ogni giorno sull'S&P 500.|Volumi molto alti nei cali segnalano panico.|Vanno confrontati con la media.|Yahoo Finance
armor_index|Indice Armor|Dati tecnici di base|L'indice di Armor da 1 a 100 sul pericolo di calo e nervosità del mercato.|È il riassunto di tutto il lavoro del motore Titan.|Sotto 35 tranquillo; 35-40 neutro; 40-45 allarme; da 45 pericolo.|Calcolato da Armor
rel_banche|Banche rispetto al mercato|Mercati e fondi|Rapporto tra l'indice delle banche regionali USA e l'S&P 500.|Le banche si indeboliscono prima delle crisi di credito.|Scende = stress sulle banche.|Calcolato da Yahoo Finance
kre|Banche regionali USA (prezzo)|Mercati e fondi|Il prezzo di un fondo che replica le banche regionali americane.|Le banche piccole sono le prime a soffrire quando i tassi salgono.|Scende = banche sotto stress.|Yahoo Finance
rel_small|Piccole aziende rispetto alle grandi|Mercati e fondi|Rapporto tra le piccole aziende USA (Russell 2000) e l'S&P 500.|Le piccole aziende sono più fragili: salgono se l'economia va bene.|Sale = voglia di rischio; scende = prudenza.|Calcolato da Yahoo Finance
rel_eqw|Mercato diffuso o in mano a pochi|Mercati e fondi|Rapporto tra l'S&P 500 con pesi uguali e l'S&P 500 normale.|Mostra se il rialzo è diffuso o portato da pochi giganti.|Scende = comandano pochi giganti (mercato più fragile).|Calcolato da Yahoo Finance
rel_cicl|Consumi di lusso rispetto ai consumi di base|Mercati e fondi|Rapporto tra i settori dei beni voluttuari e quelli dei beni di prima necessità.|Quando le famiglie sono fiduciose comprano di più i beni voluttuari.|Sale = fiducia; scende = prudenza.|Calcolato da Yahoo Finance
rel_semi|Chip rispetto al mercato|Mercati e fondi|Rapporto tra il settore dei semiconduttori e l'S&P 500.|I chip guidano il rialzo dell'intelligenza artificiale.|Sale = entusiasmo tecnologico; scende bruscamente = timori.|Calcolato da Yahoo Finance
smh|Semiconduttori (prezzo)|Mercati e fondi|Il prezzo di un fondo che replica le maggiori aziende di chip.|Il termometro dell'entusiasmo per l'intelligenza artificiale.|Segue i chip.|Yahoo Finance
rel_trasp|Trasporti rispetto al mercato|Mercati e fondi|Rapporto tra le aziende di trasporto e l'S&P 500 (regola di Dow).|Se le merci non viaggiano, l'economia sta rallentando.|Scende = economia reale in rallentamento.|Calcolato da Yahoo Finance
iyt|Trasporti USA (prezzo)|Mercati e fondi|Il prezzo di un fondo che replica le aziende di trasporto americane.|I trasporti anticipano l'economia reale.|Segue i trasporti.|Yahoo Finance
rel_rame_oro|Rame rispetto all'oro|Mercati e fondi|Rapporto tra il prezzo del rame (economia in crescita) e quello dell'oro (rifugio).|Se il rame sale sull'oro, il mercato è fiducioso.|Sale = fiducia; scende = prudenza.|Calcolato da Yahoo Finance
rel_emergenti|Mercati emergenti rispetto al mondo|Mercati e fondi|Rapporto tra i mercati emergenti e l'indice mondiale.|Gli emergenti soffrono per primi nei momenti di paura e di dollaro forte.|Scende = fuga dal rischio.|Calcolato da Yahoo Finance
sec_xlb|Settore materiali|Mercati e fondi|Prezzo del fondo che replica le aziende dei materiali (chimica, miniere).|Settore legato al ciclo economico.|Segue il settore.|Yahoo Finance
sec_xlc|Settore comunicazioni|Mercati e fondi|Prezzo del fondo che replica telecomunicazioni e media.|Include grandi aziende come Alphabet e Meta.|Segue il settore.|Yahoo Finance
sec_xle|Settore energia|Mercati e fondi|Prezzo del fondo che replica petrolio e gas.|Sale con il petrolio e con le tensioni geopolitiche.|Segue il settore.|Yahoo Finance
sec_xlf|Settore finanza|Mercati e fondi|Prezzo del fondo che replica banche e assicurazioni.|Le banche stanno bene quando l'economia e il credito vanno bene.|Segue il settore.|Yahoo Finance
sec_xli|Settore industria|Mercati e fondi|Prezzo del fondo che replica le aziende industriali.|Legato al ciclo economico.|Segue il settore.|Yahoo Finance
sec_xlk|Settore tecnologia|Mercati e fondi|Prezzo del fondo che replica il settore tecnologico USA.|È il settore più grande e quello che guida il mercato.|Segue il settore.|Yahoo Finance
sec_xlp|Settore beni di prima necessità|Mercati e fondi|Prezzo del fondo che replica cibo, bevande e igiene.|Settore difensivo: regge meglio nei cali.|Sale relativamente nei momenti di paura.|Yahoo Finance
sec_xlre|Settore immobiliare|Mercati e fondi|Prezzo del fondo che replica le società immobiliari.|Molto sensibile ai tassi di interesse.|Scende quando i tassi salgono.|Yahoo Finance
sec_xlu|Settore servizi pubblici|Mercati e fondi|Prezzo del fondo che replica luce, gas e acqua.|Settore difensivo e sensibile ai tassi.|Sale relativamente nei momenti di paura.|Yahoo Finance
sec_xlv|Settore salute|Mercati e fondi|Prezzo del fondo che replica farmaceutica e sanità.|Settore difensivo.|Segue il settore.|Yahoo Finance
sec_xly|Settore beni voluttuari|Mercati e fondi|Prezzo del fondo che replica consumi non essenziali (auto, viaggi, negozi).|Sale quando le famiglie sono fiduciose.|Segue il settore.|Yahoo Finance
"""


def _carica() -> dict:
    out = {}
    for riga in _R.strip().splitlines():
        p = [x.strip().replace("{F}", FONTE_FRED) for x in riga.split("|")]
        if len(p) == 7:
            out[p[0]] = {"nome": p[1], "gruppo": p[2], "cosa": p[3], "perche": p[4], "lettura": p[5], "fonte": p[6]}
    return out


DATI = _carica()


def scheda(k: str):
    """(cos'è, perché conta, come si legge, fonte) nel formato di glossario_serie, oppure None."""
    d = DATI.get(k)
    if d is None:
        return _archivio(k)
    return (d["cosa"], d["perche"], d["lettura"], d["fonte"])


_SINGOLE = {   # serie Yahoo aggiunte il 23/11/2026 per le ricerche future (nome, cosa)
    "tlt": ("ETF dei titoli di Stato USA a 20+ anni", "Prezzo di un fondo che replica i titoli di Stato americani a lunga scadenza: scende quando i rendimenti salgono."),
    "shy": ("ETF dei titoli di Stato USA a 1-3 anni", "Prezzo di un fondo sui titoli di Stato americani a breve scadenza: segue le attese sui tassi della Fed."),
    "lqd": ("ETF obbligazioni aziendali sicure (investment grade)", "Prezzo di un fondo sulle obbligazioni di aziende solide: scende quando il credito si irrigidisce."),
    "jnk": ("ETF obbligazioni aziendali rischiose (high yield)", "Prezzo di un fondo sulle obbligazioni di aziende più rischiose: cala per primo quando cresce la paura sul credito."),
    "emb": ("ETF obbligazioni dei paesi emergenti", "Prezzo di un fondo sui titoli di Stato dei paesi emergenti in dollari: misura la fiducia verso i mercati fragili."),
    "kbe": ("ETF delle banche USA", "Prezzo di un fondo sulle banche americane: le banche soffrono per prime nelle crisi finanziarie."),
    "rut": ("Russell 2000", "Indice delle piccole aziende americane: più sensibile al credito e all'economia reale."),
    "tnx": ("Rendimento dei titoli di Stato USA a 10 anni", "Rendimento (in %) del Treasury a 10 anni: tassi che salgono pesano sulle azioni care."),
    "fvx": ("Rendimento dei titoli di Stato USA a 5 anni", "Rendimento (in %) del Treasury a 5 anni."),
    "irx": ("Rendimento dei buoni del Tesoro USA a 13 settimane", "Rendimento (in %) a brevissimo termine, vicino al tasso della Fed."),
    "tyx": ("Rendimento dei titoli di Stato USA a 30 anni", "Rendimento (in %) del Treasury a 30 anni."),
    "vxn": ("Paura sul Nasdaq 100 (VXN)", "Come il VIX ma per il Nasdaq 100: sopra 30 indica stress sulle azioni tecnologiche."),
    "vxd": ("Paura sul Dow Jones (VXD)", "Come il VIX ma per il Dow Jones."),
    "ovx": ("Paura sul petrolio (OVX)", "Volatilità attesa del petrolio: sale con shock di offerta e con le crisi."),
    "gvz": ("Paura sull'oro (GVZ)", "Volatilità attesa dell'oro: sale quando gli investitori cercano rifugio."),
    "jpy": ("Cambio dollaro/yen", "Quanti yen servono per un dollaro: movimenti bruschi dello yen possono scaricare operazioni di carry trade."),
}


def _archivio(k: str):
    """Serie solo archiviate per le ricerche future (accumulo.py): non compaiono nell'app, ma hanno una spiegazione comune."""
    if k in _SINGOLE:
        n, c = _SINGOLE[k]
        return (f"{n}. {c}", "Per ora non entra in nessun indice: è un archivio per cercare segnali che anticipano le correzioni.", "Si legge come ogni serie storica: conta il confronto con il passato.", "Yahoo Finance.")
    for pre, cosa, fonte in (
            ("cn_", "Prezzo di chiusura di un indice o di un fondo usato per misurare lo sbilanciamento del mercato su pochi titoli e sulla tecnologia (Sovraccarico del mercato).", "Yahoo Finance."),
            ("xv_", "Volume giornaliero scambiato (quante quote o azioni passano di mano in un giorno) di uno strumento di Borsa.", "Yahoo Finance, dal 2015."),
            ("x_", "Prezzo di chiusura giornaliero di un indice, di un fondo (ETF), di una valuta, di una materia prima o di una criptovaluta, archiviato per le ricerche future.", "Yahoo Finance."),
            ("f_", "Serie economica o finanziaria della Federal Reserve (tassi, credito, lavoro, prezzi, produzione, cambi), archiviata per le ricerche future.", "FRED, Federal Reserve di St. Louis."),
            ("bce_", "Dato della Banca centrale europea: stress sistemico (CISS), rendimenti dei titoli di Stato euro, tassi della BCE o cambi dell'euro.", "BCE."),
            ("mmfalt_", "Attività totali dei fondi monetari USA, mensile (fonte di riserva per la serie settimanale FRED WRMFNS, ferma al 05/10/2026).", "OFR (Money Market Fund Monitor)."),
            ("ofr_", "Indice di stress finanziario dell'Office of Financial Research (Tesoro USA) o una sua componente: credito, valutazioni, finanziamento, beni rifugio, volatilità.", "OFR."),
            ("ust_", "Rendimento ufficiale del Tesoro americano per una scadenza (titoli nominali, buoni a breve o rendimenti reali).", "Dipartimento del Tesoro USA."),
            ("fisc_", "Conti dello Stato americano: cassa del Tesoro presso la Fed o debito pubblico.", "Treasury FiscalData."),
            ("wiki_", "Quante persone ogni giorno aprono la pagina di Wikipedia su un tema di crisi: misura l'attenzione del pubblico.", "Wikimedia."),
            ("gdelt_", "Quanto (o con che tono) i giornali di tutto il mondo parlano di un tema di crisi.", "GDELT."),
            ("cripto_", "Dati sul mondo cripto: stablecoin in circolazione, fondi nella finanza decentralizzata o indice di paura/avidità.", "DefiLlama, Alternative.me."),
            ("nyfed_", "Tasso o volume dei prestiti overnight garantiti da titoli di Stato (SOFR e simili): misura la tensione nel finanziamento delle banche.", "Federal Reserve di New York."),
            ("di_", "Misura ricavata dalle barre a 5 minuti di uno strumento: ampiezza della giornata, volatilità realizzata, andamento della prima e dell'ultima ora.", "Calcolato da Armor su dati Yahoo."),
            ("d_", "Misura calcolata sui 503 titoli dell'S&P 500: ampiezza (quanti titoli salgono o stanno sopra le medie), nuovi massimi e minimi, dispersione, correlazione fra titoli, concentrazione dei volumi.", "Calcolato da Armor su dati Yahoo."),
            ("jgb_", "Rendimento dei titoli di Stato giapponesi per una scadenza: serve a seguire il carry trade sullo yen.", "Ministero delle Finanze del Giappone."),
            ("efts_", "Quanti documenti depositati alla SEC in un giorno contengono una parola di difficoltà (continuità aziendale, covenant, fallimento…).", "SEC EDGAR, ricerca a testo pieno."),
            ("secmod_", "Quanti moduli di un certo tipo vengono depositati alla SEC ogni giorno (quotazioni, ritardi nei bilanci, uscite dalla Borsa…).", "SEC EDGAR."),
            ("gnews_", "Quanti articoli al giorno escono su un tema di crisi (corsa agli sportelli, stretta di credito, licenziamenti…).", "Google News."),
            ("retail_", "Attività dei piccoli investitori sui forum online (menzioni di titoli).", "ApeWisdom."),
            ("aaii_", "Sondaggio settimanale dei piccoli investitori americani: quanti si dicono rialzisti, neutrali o ribassisti.", "AAII."),
            ("tsa_", "Persone che passano ogni giorno i controlli aeroportuali americani: indicatore rapido dell'economia reale.", "TSA."),
            ("cboe_pc_", "Rapporto tra opzioni put (di protezione) e call (di scommessa al rialzo) scambiate ogni giorno: più è alto, più gli investitori si proteggono.", "CBOE."),
            ("cboe_", "Storia completa di un indice della paura di Cboe (VIX e gli altri: a 9 giorni, 3 e 6 mesi, paura sulla paura, protezione dai crolli, Nasdaq, piccole aziende, petrolio, oro, mercati emergenti, Apple, Amazon). Più è alto, più gli investitori pagano per proteggersi.", "Cboe, storia giornaliera."),
            ("ff_", "Rendimento giornaliero (in %) dei fattori o dei settori di Borsa americani dal 1926: mercato, aziende piccole contro grandi, care contro economiche, qualità, momentum, o uno dei 49 settori.", "Ken French, Dartmouth."),
            ("dtcc_", "Riepilogo giornaliero delle operazioni reali comunicate al pubblico alla DTCC: numero di operazioni e importo scambiato su CDS (assicurazioni contro il fallimento di aziende e indici), tassi, cambi, azioni e materie prime. Sulle operazioni sui CDS degli indici anche il prezzo medio.", "DTCC, diffusione pubblica dei prezzi (PPD).")):
        if k.startswith(pre):
            return (cosa, "Per ora non entra in nessun indice: è un archivio per cercare, fra qualche mese, segnali che anticipano le correzioni.",
                    "Si legge come ogni serie storica: conta il confronto con i valori passati.", fonte)
    return None


def _dai_grafici() -> dict:
    """Le schede dei grafici di confronto (glossario_serie.G), con il nome dell'etichetta del grafico."""
    out = {}
    try:
        from . import confronto, glossario_serie
        for k, label, *_ in confronto.SERIES:
            g = glossario_serie.G.get(k)
            if g and not k.startswith("pm_") and k not in DATI:
                out[k] = {"nome": label, "gruppo": "Indici, volatilità, materie prime e altri dati dei grafici", "cosa": g[0], "perche": g[1], "lettura": g[2], "fonte": g[3] if len(g) > 3 else ""}
    except Exception:  # noqa: BLE001
        pass
    return out


def html() -> str:
    """Elenco ricercabile di tutti i dati spiegati, per gruppo."""
    import html as _h
    e = _h.escape
    gruppi: dict = {}
    for k, d in {**DATI, **_dai_grafici()}.items():
        gruppi.setdefault(d["gruppo"], []).append((k, d))
    out = ["<input id='gdq' type='search' placeholder='Cerca un dato (es. inflazione, credito, liquidità)…' class='glq'><div id='gdlist'>"]
    for g in sorted(gruppi):
        out.append(f"<h4 class='gdg'>{e(g)}</h4>")
        for k, d in sorted(gruppi[g], key=lambda x: x[1]["nome"]):
            out.append(f"<details class='gl gd'><summary>{e(d['nome'])}</summary><p>{e(d['cosa'])}</p><p><b>Perché conta:</b> {e(d['perche'])}</p>"
                       f"<p><b>Come si legge:</b> {e(d['lettura'])}</p><p class='mu'>Fonte: {e(d['fonte'])}</p></details>")
    out.append("</div><script>(function(){var q=document.getElementById('gdq');if(!q)return;q.oninput=function(){var v=q.value.toLowerCase();"
               "document.querySelectorAll('#gdlist .gd').forEach(function(x){x.style.display=x.textContent.toLowerCase().indexOf(v)>=0?'':'none'});"
               "document.querySelectorAll('#gdlist .gdg').forEach(function(h){var n=h.nextElementSibling,s=false;while(n&&n.classList.contains('gd')){if(n.style.display!=='none')s=true;n=n.nextElementSibling}h.style.display=s?'':'none'})}})();</script>")
    return "".join(out)
