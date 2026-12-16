"""Simulazioni in background (MOT-03): la tabella run_simulazione fa da coda.

Un endpoint crea la run con `crea_run` e risponde subito; il worker, avviato con l'app,
prende le run in coda e le esegue con l'esecutore del loro tipo. Il frontend segue
l'avanzamento con GET /run/{id}.
"""
