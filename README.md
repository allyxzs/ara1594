# ARA 1594 — Witness Statement Organizer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Every statement on one honest timeline.

## What it does

Witness Statement Organizer — statement timeline cards. Local-first, private, zero dependencies, Python standard library only. Interface complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and saved preference.

## Demo (real output)

```json
{
  "total": 6,
  "witnesses": [
    "Ana Ribeiro",
    "Bruno Costa",
    "Carla Nunes"
  ],
  "witness_count": 3,
  "signed": 5,
  "unsigned": 1,
  "completeness_pct": 83.3,
  "conflicts": [
    {
      "event": "gate opened",
      "date": "2026-03-02",
      "spread_minutes": 45,
      "witnesses": [
        "Ana Ribeiro",
        "Bruno Costa"
      ]
    }
  ],
  "conflict_count": 1,
  "timeline": [
    {
      "witness": "Ana Ribeiro",
      "date": "2026-03-02",
      "time": "09:10",
      "event": "gate opened",
      "note": "Saw the gate open",
      "signed": true,
      "gap_days_from_previous": 0
    },
    {
      "witness": "Bruno Costa",
      "date": "2026-03-02",
      "time": "09:55",
      "event": "gate opened",
      "note": "Heard the gate later",
      "signed": true,
      "gap_days_from_previous": 0
    },
    {
      "witness": "Ana Ribeiro",
      "date": "2026-03-03",
      "time": "14:00",
      "event": "document delivered",
      "note": "Envelope handed over",
      "signed": true,
      "gap_days_from_previous": 1
    },
    {
      "witness": "Carla Nunes",
      "date": "2026-03-05",
      "time": "11:30",
      "event": "meeting",
      "note": "Present at meeting",
      "signed": false,
      "gap_days_from_previous": 2
    },
    {
      "witness": "Bruno Costa",
      "date": "2026-03-08",
      "time": "16:20",
      "event": "photo taken",
      "note": "Photo of the yard",
      "signed": true,
      "gap_days_from_previous": 3
    },
    {
      "witness": "Carla Nunes",
      "date": "2026-03-12",
      "time": "10:00",
      "event": "follow-up call",
      "note": "Call summary",
      "signed": true,
      "gap_days_from_previous": 4
    }
  ]
}
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```sh
./bin/ara1594 demo
./bin/ara1594 organize exemplo/dados.json
./bin/ara1594 grafico assets/grafico.svg
./bin/ara1594 serve   # http://127.0.0.1:15940
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1594","porta":15940}`
- `GET /api/demo`
- `POST /api/organize` with the example JSON shape.

## Tests

```sh
make check
```

Tests cover the core logic, the three UI dictionaries (same keys in EN/PT/ES), the language selector, and that the three READMEs exist and link to each other.

## Privacy

Runs only on `127.0.0.1:15940`. No external network, no CDN, no telemetry, no accounts. Your data stays on your machine.

## Honest limits

Honest limit: this is an organizational and educational tool only. It does not provide legal advice, does not create a lawyer–client relationship, and does not replace a qualified lawyer, legal aid service, court, or official source. Verify deadlines, dates and terms for your jurisdiction.

Fictional demo data only; reference dates are fixed for reproducibility. General information may not match your jurisdiction, court, clinic or official calendar.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
