# Protocollo: T2 attivato solo quando il Crollo e' gia' teso (10/12/2026, scritto PRIMA dei calcoli)
Richiesta dell'utente: usare l'Avviso presto (T2 = massimo fra formula di Gemini e allarme veloce) solo quando l'Indice crollo raggiunge certi valori, per avere un Crollo meno allarmista ma meno in ritardo.
Dati e costruzione: identici a PROTOCOLLO_CROLLO_DUESTADI.md (scelta 2001-2014, verifica dal 2015, percentile espanso dal 2001, scala a tratti, soglia dei falsi allarmi = 95 percentile dei giorni calmi 2001-2014).
## Candidati (6, fissati ora)
Sia C il Crollo attuale in scala 1-100 e T2 come sopra. Soglia g in {35, 40, 50} (limiti reali delle fasce del Crollo: 35 nessuna tensione, 40 passaggio, 60 mercato teso; 50 e' il punto intermedio).
- H1(g): vale T2 se C >= g, altrimenti vale C.
- H2(g): vale T2 se C >= g, altrimenti vale il minimo fra C e T2.
Nessun altro parametro, nessuna altra soglia. Scelta del vincitore sul 2001-2014: media delle due AUC (calo a 10 sedute, calo profondo); a pari merito (differenza < 0,005) vince il candidato con meno falsi allarmi.
## Verifica dal 2015 (due serie di criteri, fissate ora)
A) Sostituzione dell'Indice crollo: i cinque criteri di PROTOCOLLO_CROLLO_DUESTADI.md (AUC +0,03 e sopra il caso, tabella per zone, distacco +5, falsi <= vecchio +1 punto, protezione +0,10).
B) Seconda riga «meno allarmista ma meno in ritardo» (obiettivo dichiarato dall'utente): (1) falsi allarmi sui giorni calmi <= quelli del Crollo attuale; (2) distacco prima dei picchi >= quello del Crollo +5; (3) protezione >= quella del Crollo - 0,05; (4) AUC calo a 10 sedute >= quella del Crollo - 0,01.
Se A passa: il Crollo cambia. Se passa solo B: T2 con attivazione diventa una seconda riga nell'app, il Crollo resta. Se nessuno passa: non si cambia nulla. L'esito si scrive comunque (ESITO_CROLLO_ATTIVAZIONE.md).
Avvertenza: nono giro di prove sugli stessi dati; il verdetto finale e' sui dati futuri (registro delle concordanze).
