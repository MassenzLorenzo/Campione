#!/bin/sh
# Aggiorna l'API di Campione sul VPS (INF-04, ADR 0008).
#
# La lancia GitHub Actions dopo ogni merge su main, con una chiave che in authorized_keys
# può eseguire solo questo script (command="/opt/campione/aggiorna.sh",restrict).
# L'unico dato che arriva da fuori è il commit da pubblicare, e viene controllato.
# A mano: /opt/campione/aggiorna.sh <commit di 40 caratteri>
#
# Scarica l'immagine del commit, la avvia (all'avvio l'API applica le migrazioni) e
# controlla /health. Se l'API non risponde, rimette la versione di prima.
set -eu

IMMAGINE=ghcr.io/massenzlorenzo/campione-api

cd "$(dirname "$0")"

TAG="${SSH_ORIGINAL_COMMAND:-${1:-}}"
# Solo cifre esadecimali (niente spazi né a capo) ed esattamente 40 caratteri
case "$TAG" in
  "" | *[!0-9a-f]*) TAG_VALIDO=no ;;
  *) TAG_VALIDO=si ;;
esac
if [ "$TAG_VALIDO" != si ] || [ "${#TAG}" -ne 40 ]; then
  echo "Serve il commit da pubblicare: 40 caratteri esadecimali." >&2
  exit 2
fi

PRECEDENTE=$(sed -n 's/^API_TAG=//p' .env 2>/dev/null || true)

imposta_tag() {
  { grep -v '^API_TAG=' .env 2>/dev/null || true; echo "API_TAG=$1"; } > .env.nuovo
  mv .env.nuovo .env
}

risponde() {
  for _ in $(seq 1 45); do
    if docker exec campione-api python -c \
      "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" \
      > /dev/null 2>&1; then
      return 0
    fi
    sleep 2
  done
  return 1
}

# Tiene solo l'immagine in produzione e quella di prima, per tornare indietro a mano.
pulisci_immagini() {
  docker image ls "$IMMAGINE" --format '{{.Tag}}' | while read -r vecchio; do
    case "$vecchio" in
      "$TAG" | "$PRECEDENTE" | latest) ;;
      *) docker image rm "$IMMAGINE:$vecchio" > /dev/null 2>&1 || true ;;
    esac
  done
}

imposta_tag "$TAG"
docker compose pull --quiet api
docker compose up -d api

if risponde; then
  echo "API aggiornata al commit $TAG"
  pulisci_immagini
  exit 0
fi

echo "L'API non risponde su /health. Ultimi log:" >&2
docker compose logs --tail 80 api >&2
if [ -n "$PRECEDENTE" ]; then
  echo "Torno al commit $PRECEDENTE." >&2
  imposta_tag "$PRECEDENTE"
  docker compose up -d api
fi
exit 1
