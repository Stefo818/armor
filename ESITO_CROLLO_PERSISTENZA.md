# Esito: T2 con persistenza (10/12/2026)
Protocollo: PROTOCOLLO_CROLLO_PERSISTENZA.md (commit prima dei calcoli). Script: scratch/crollo_persistenza.py.
Dal 2015: P3 distacco +4,3, falsi 6,4%, AUC 0,701; P5 distacco +4,1, falsi 4,9%, AUC 0,698; P8 distacco +3,9, falsi 5,7%, AUC 0,700 (T2 da solo: +4,7, 6,4%, 0,705; Crollo: -2,3, 16,2%, 0,703).
Registro (soglia 60, 16 episodi dal 2002): prima del picco P3 5, P5 4, P8 3 (T2: 9); falsi allarmi P3 48, P5 30, P8 17 (T2: 81).
Criteri: nessun candidato passa tutti e quattro. P5 passa 1, 2, 3 ma non 4 (4 episodi su 16 prima del picco).
Lettura: la persistenza taglia i falsi allarmi (81 -> 30 con P5) ma costa anticipo nel registro (9 -> 4 episodi prima del picco), perche' i primi giorni di allarme sono proprio quelli che anticipano. T2 resta com'e', in prova. Per l'obiettivo "anticipo prima di tutto" il compromesso non si migliora con la sola persistenza.
