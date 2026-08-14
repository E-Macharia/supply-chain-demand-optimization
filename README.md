# Week 8 — Supply Chain Optimization Model & Quarterly Operations Review

**Due:** End of Week 8, Friday 17:00 EAT

## Contents

```
├── notebooks/
│   └── week8_supply_chain_optimization.ipynb   # Part A — executed, all outputs saved
├── data/
│   ├── historical_demand.csv                   # self-sourced synthetic demand dataset
│   └── generate_demand_data.py                 # reproducible generator for the dataset above
├── outputs/                                     # chart images exported from the notebook
├── slides/
│   ├── Week8_Ops_Review_Macharia.pptx           # Part B — editable slide deck + speaker notes
│   └── Week8_Ops_Review_Macharia.pdf            # Part B — Slide Deck PDF (submission format)
├── hackathon2_reflection.md                     # Part C
└── README.md
```

## Part A — Technical Notebook
`notebooks/week8_supply_chain_optimization.ipynb` covers, in order: data prep and
seasonality visualization, a Prophet demand forecast (45-day horizon, promotion
regressor + native holiday effects, evaluated on a held-out window — **MAPE 4.3%,
RMSE 26.1 units**), safety-stock/reorder-point calculation at a 95% service level
(**115 units / 3,427 units**), a 200-trial Monte Carlo stockout simulation with vs.
without the safety-stock buffer, and a PuLP linear program that produces a least-cost
distribution plan across a 3-warehouse network (**KES 356,407** optimal cost). All
assumptions (lead time, service level, regional demand split, warehouse capacities)
are documented in the notebook's closing markdown section.

No dataset was supplied with the brief, so `data/generate_demand_data.py` builds a
realistic synthetic two-year daily demand series (trend + weekly/yearly seasonality +
promotions + holidays + noise) — fully reproducible and swappable for a real POS feed.

## Part B — Management Briefing
`slides/Week8_Ops_Review_Macharia.pptx` is a full 10-slide deck (Executive Summary,
Safety & Equipment Health recap, Supply Chain Performance, Strategic Recommendations,
and a CFO Q&A simulation slide), with a complete **speaker script in the notes of every
slide** — written to run ~15 minutes when read aloud.

**Note on the required video:** I can't record or generate an actual spoken-and-filmed
presentation — that has to be a real person on camera. The deck above is built to be
recorded from directly: open it, hit presenter view, and the notes pane has the full
script (including the CFO answer) slide by slide. Two slides (Safety & Equipment Health
recap, slides 4–5) use placeholders for the Week 6/7 figures, since those results
weren't available as source material here — swap in your real numbers before recording,
using the bracketed talking points as a guide.

## Part C — Hackathon Reflection
`hackathon2_reflection.md` — 183 words, answering the three required questions.
