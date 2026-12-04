#!/usr/bin/env bash
# Genera con fal (cola) y descarga el resultado.
# Uso: fal_gen.sh <endpoint> <json_de_entrada | @fichero.json> <salida_sin_extension>
# Las imágenes de referencia locales se pasan como data URI dentro del JSON (usar @fichero si es grande).
# La autenticación la añade el proxy del entorno; la clave que se envía aquí es un marcador.
set -euo pipefail
ep="$1"; body="$2"; out="$3"
if [[ "$body" == @* ]]; then bodyfile="${body#@}"; else bodyfile=$(mktemp); printf '%s' "$body" > "$bodyfile"; fi
auth="Authorization: Key placeholder"
sub=$(curl -sS --max-time 60 -X POST "https://queue.fal.run/$ep" -H "$auth" -H "Content-Type: application/json" --data-binary @"$bodyfile")
status_url=$(jq -r '.status_url // empty' <<<"$sub"); resp_url=$(jq -r '.response_url // empty' <<<"$sub")
[ -z "$status_url" ] && { echo "Error al enviar: $sub" >&2; exit 1; }
for i in $(seq 1 120); do
  st=$(curl -sS --max-time 30 "$status_url" -H "$auth" | jq -r '.status')
  [ "$st" = "COMPLETED" ] && break
  case "$st" in FAILED|ERROR) echo "Falló: $st" >&2; exit 1;; esac
  sleep 5
done
res=$(curl -sS --max-time 60 "$resp_url" -H "$auth")
mkdir -p "$(dirname "$out")"
n=0
for url in $(jq -r '[.images[]?.url, .image?.url, .model_mesh?.url, .model_glb?.url] | map(select(.!=null)) | .[]' <<<"$res"); do
  ext="${url##*.}"; ext="${ext%%\?*}"; f="$out${n/#0/}.$ext"; [ $n -gt 0 ] && f="${out}_$n.$ext"
  curl -sS --max-time 120 -o "$f" "$url"; echo "$f"; n=$((n+1))
done
[ $n -eq 0 ] && { echo "Sin ficheros en la respuesta: $res" >&2; exit 1; }
jq -c --arg ep "$ep" --slurpfile body <(jq 'walk(if type=="string" and startswith("data:") then "<imagen local>" else . end)' "$bodyfile") --arg out "$out" '{endpoint:$ep, input:$body[0], output:$out, seed:(.seed // null), description:(.description // null)}' <<<"$res" >> "$(dirname "$out")/fal_manifest.jsonl"
