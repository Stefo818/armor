# Protocollo: T2 con persistenza, priorita' all'anticipo (10/12/2026, scritto PRIMA dei calcoli)
Obiettivo dichiarato dall'utente: la priorita' e' anticipare il calo; subito dopo, il minor numero possibile di falsi allarmi. Base: T2 (massimo fra formula di Gemini e allarme veloce), il migliore sull'anticipo (9 episodi su 16 prima del picco, nessuno mancato).
Idea: scatta solo se T2 resta alto per alcune sedute di fila, cosi' un picco isolato di un giorno non fa rumore.
Costruzione e dati: identici a PROTOCOLLO_CROLLO_ATTIVAZIONE.md (percentile espanso dal 2001, scala a tratti, scelta 2001-2014, verifica dal 2015).
## Candidati (3, fissati ora)
Sul percentile di T2: P3 = minimo mobile delle ultime 3 sedute; P5 = minimo mobile delle ultime 5; P8 = minimo mobile delle ultime 8. Nessun altro parametro.
## Criteri (dal 2015, rispetto a T2 e al Crollo)
1) distacco prima dei picchi 2018-2024 >= +3 (T2 da solo: +4,7; Crollo: -2,3);
2) falsi allarmi sui giorni calmi <= 5,0% (T2 da solo: 6,4%; Crollo: 16,2%);
3) AUC calo a 10 sedute >= 0,695 (Crollo 0,703);
4) registro delle concordanze (soglia 60, tutti i 16 episodi dal 2002): almeno 8 episodi su 16 segnalati prima del picco e al massimo 65 tratti di falso allarme (T2 da solo: 9 e 81).
Il candidato che passa tutti e quattro i criteri vince; fra piu' candidati che passano, la finestra piu' corta (meno ritardo). Se passa: «Allerta precoce» nell'app usa quella versione. Se nessuno passa: T2 resta com'e', in prova. L'esito si scrive comunque (ESITO_CROLLO_PERSISTENZA.md).
Avvertenza: decimo giro sugli stessi dati; il verdetto finale e' sui dati futuri.
