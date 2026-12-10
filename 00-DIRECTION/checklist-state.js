window.__CHECKLIST_DATA = {
  "title": "RAG de référence",
  "subtitle": "Planification dynamique et suivi en temps réel",
  "progress": 60,
  "completedSteps": 3,
  "totalSteps": 5,
  "statusText": "TERMINÉ (PARTIEL)",
  "statusColor": "#f59e0b",
  "gateText": "PORTE : PARTIEL",
  "gateColor": "#f59e0b",
  "audioUrl": null,
  "phases": [
    {
      "title": "Phase Principale",
      "subtitle": "",
      "steps": [
        {
          "id": "P0",
          "title": "Phase 0 : plan et sources",
          "desc": "",
          "status": "done",
          "proof": "verdict PASS 7/7 (Assert OK: test -s 00-DIRECTION/phase-0-verdict.md)"
        },
        {
          "id": "P1",
          "title": "Phase 1 : ingestion, branchement, vision",
          "desc": "",
          "status": "done",
          "proof": "14 tests code 0, verdict PASS (Assert OK: .venv/bin/python -m unittest discover -s tests)"
        },
        {
          "id": "P2",
          "title": "Phase 2 : index, recherche, réponse",
          "desc": "",
          "status": "done",
          "proof": "couverture 40/40, traites=0, disconnect 0 passage (Assert OK: ./rag.sh update)"
        },
        {
          "id": "P3",
          "title": "Phase 3 : mesures jeu d or, démo 10 questions",
          "desc": "",
          "status": "pending",
          "proof": ""
        },
        {
          "id": "P4",
          "title": "Phase 4 : migration, docs, gitleaks, commit",
          "desc": "",
          "status": "pending",
          "proof": ""
        }
      ]
    }
  ],
  "closedAt": "2026-12-10T10:16:40.641565+00:00"
};
