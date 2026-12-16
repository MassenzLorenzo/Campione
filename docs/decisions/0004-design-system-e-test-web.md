# 0004 · Design system dell'interfaccia e test del web

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo, nella review di DES-01 (#5)

## Contesto
Le issue UI degli step (S1-02, S2-02, S3-02, S4-02, S5-02, S7-03) e APP-02 devono usare lo stesso aspetto e gli stessi componenti. Dal Crazy 8 del 25 novembre 2026 sono uscite schede vincenti di stili diversi: B1, B2 e B7 (fondo crema, blu notte, arancio), C5 e C6 (viola), D6 (wireframe). In `apps/web` non c'era un modo di testare la logica dell'interfaccia: i comandi prevedevano solo lint, tipi e build.

## Opzioni considerate
1. Stile delle schede B per tutto, con un colore per fase come nel flusso finale.
2. Stile viola delle schede C, più vicino a una dashboard.
3. Restare sui colori neutri predefiniti di shadcn/ui.

Per i test del web: Vitest sulle funzioni pure, oppure Vitest più Testing Library e jsdom per provare anche i componenti, oppure nessun test.

## Decisione
Stile delle schede B (la persona con più schede nel flusso finale), definito come token Tailwind in `apps/web/app/globals.css` e componenti in `apps/web/components/campione/`. Vitest solo sulle funzioni pure in `apps/web/lib/`, eseguito con `npm test`.

## Conseguenze
- Le issue UI usano i token e i componenti esistenti. Un colore o un componente nuovo si aggiunge al design system, non nella singola pagina.
- La logica (formati, dati dei grafici, stato degli step) va in `lib/` dove si testa. I componenti si controllano a vista finché non serve Testing Library. Aggiornato dall'ADR 0008: i componenti con stato o effetti si testano con Testing Library e jsdom.
- La CI del web (`.github/workflows/ci.yml`) esegue anche `npm test`.
- Da rivedere dopo i primi test con utenti, se lo stile non risulta chiaro.
