# Protocollo: regola a due stadi (stato di tensione + innesco veloce) (05/12/2026)
Scritto PRIMA di calcolare. Parte da ESITO_CROLLO_V2RAPIDO.md e dal registro delle concordanze (data/concordanza.json): l'indice attuale separa bene i giorni rischiosi ma scatta tardi; la formula di Gemini (V2b) avvisa prima ma con piu' falsi allarmi; l'allarme veloce non manca mai un calo ma sbaglia spesso. Idea: non farne la media, ma farli lavorare in due stadi.
Serie in percentile espanso dal 2001: p_att (indice attuale), p_v2b (V2b, CAPE ritardato 31 giorni), p_rap (allarme veloce).
Cinque candidati fissati ora:
T1 = min(p_att, p_rap) (serve che sia teso lo stato E scatti l'innesco: pochi falsi allarmi, risposta veloce)
T2 = max(p_v2b, p_rap) (basta uno dei due: piu' avvisi)
T3 = p_v2b x (0,5 + 0,5 x p_att) (la formula di Gemini smorzata quando lo stato non e' teso)
T4 = media(p_v2b, p_rap)
T5 = radice(p_v2b x p_rap)
Poi stessa scala a tratti del Crollo. Scelta in 2001-2014 con la media AUC(Ya) e AUC(Yb); verifica dal 2015; soglia del caso, riferimento (indice attuale) e criteri (i)-(v) identici a PROTOCOLLO_CROLLO_V2MOLT.md. Se il vincitore passa tutti i criteri diventa il Crollo dell'app (il vecchio resta registrato). Altrimenti il vecchio resta; il vincitore va fra le varianti in prova. Esito in ESITO_CROLLO_DUESTADI.md anche se negativo.
