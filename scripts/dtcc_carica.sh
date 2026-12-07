#!/usr/bin/env bash
# Carica i file grezzi DTCC come pochi pacchetti .tar (un pacchetto = fino a 400 file) e annota in data/dtcc_archiviati.txt quelli caricati.
# Ogni archivio (release) accetta al massimo 1000 file: si usa il primo, fra dtcc-raw-2, dtcc-raw-3 ..., che ne ha meno di 900 (il vecchio dtcc-raw e' pieno).
set -u
[ -d data_raw/dtcc ] || { echo "Nessun file grezzo"; exit 0; }
rm -f /tmp/lotto_*.txt
python3 scripts/dtcc_lotti.py data_raw/dtcc /tmp/lotto
ts=$(date -u +%Y%m%d_%H%M%S)
scegli() {
  for i in $(seq 2 60); do
    t="dtcc-raw-$i"
    n=$(gh api "repos/$GITHUB_REPOSITORY/releases/tags/$t" --jq '.assets|length' 2>/dev/null)
    case "$n" in ''|*[!0-9]*) n="" ;; esac
    if [ -z "$n" ]; then
      gh release create "$t" --title "Archivio grezzo DTCC (parte $i)" --notes "File giornalieri interi scaricati da pddata.dtcc.com (uso personale di ricerca)" >/dev/null 2>&1 && { echo "$t"; return; }
      continue
    fi
    [ "$n" -lt 900 ] && { echo "$t"; return; }
  done
  echo ""
}
for l in /tmp/lotto_*.txt; do
  [ -e "$l" ] || exit 0
  n=$(basename "$l" .txt); n=${n#lotto_}
  pacco="/tmp/dtcc_raw_${ts}_${n}.tar"
  tar -C data_raw/dtcc -cf "$pacco" -T "$l"
  ok=0
  for t in 1 2 3; do
    tag=$(scegli)
    [ -n "$tag" ] || { echo "Nessun archivio disponibile"; break; }
    if timeout 900 gh release upload "$tag" "$pacco" --clobber; then ok=1; break; fi
    echo "Caricamento non riuscito su $tag (tentativo $t)"; sleep $((t*30))
  done
  if [ $ok = 1 ]; then cat "$l" >> data/dtcc_archiviati.txt; echo "Caricato $pacco su $tag ($(wc -l < "$l") file)"; else echo "ERRORE: $pacco non caricato"; fi
  rm -f "$pacco"
done
touch data/dtcc_archiviati.txt
sort -u data/dtcc_archiviati.txt -o data/dtcc_archiviati.txt
