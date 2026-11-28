# Site vs population components of ICU early-warning transport loss

The code, plans, results and research diary for one study. It asks two questions:

- **Site vs population:** when an ICU early-warning model moves to another hospital, how much of the performance loss is due to the **site**, and how much to the different **patient population**?
- **Few-label repair:** can a hospital repair the site component with a few local labels (SPRU)?

The design crosses hospital (site) with ICU unit (MICU/SICU). The tasks and data are:

- **Sepsis early warning:** PhysioNet/CinC 2019, hospitals A and B.
- **Hypotension early warning:** the same two hospitals plus PhysioNet 2012 (MIMIC-II).

Everything runs on a CPU (4 cores, 15 GB RAM).

- Status and next steps: `HANDOFF.md`
- Pre-registered plans: `experiments/plan_v*.yaml` (never edited after jobs started; `CURRENT_PLAN` points to the active one)
- Decisions: `state/decisions.md`
- Every variant tried: `state/variants_tried.csv`
- Research diary: `journal/ENTRIES/`

## 1. Install
```bash
pip install -r requirements.txt        # Python 3.13; exact versions used for all results
```

## 2. Data (open access; git-ignored under `data/raw/`)
```bash
mkdir -p data/raw/physionet2019 data/raw/physionet2012
bash scripts/download_physionet2019.sh             # repeat until it prints DONE bad=0
cd data/raw/physionet2012 && for f in set-a.tar.gz set-b.tar.gz set-c.tar.gz Outcomes-a.txt Outcomes-b.txt Outcomes-c.txt; do curl -sL -O https://physionet.org/files/challenge-2012/1.0.0/$f; done && for s in a b c; do tar xzf set-$s.tar.gz; done && cd ../../..
python3 scripts/prepare_data.py    # must print splits_v1.csv md5 0883ae5b4726bdc6fbe0c41bbc4f7d6d (split pinned in configs/)
python3 scripts/prepare_v6.py      # task T2 (hypotension) features; 2012 split pinned in configs/splits_v6_m.csv
```

## 3. Re-run experiments
The job queue is idempotent and resumable. It writes `results/<job>.json` and the prediction files.
```bash
python3 run_all.py --mode quick                    # < 10 min smoke test
bash scripts/launch.sh --workers 2                 # full current plan, detached
python3 scripts/status.py                          # progress, compute ledger
```

## 4. Reproduce the analyses
These read the committed prediction files, so no re-training is needed. Each frozen script is named with its plan.

| Table | Command |
|---|---|
| E6 factorial (H1–H3), sepsis, test | `python3 scripts/analyze_transport.py --experiment E6_confirm --split test --nboot 2000` |
| v3 controls / mechanism (H4–H6) | `python3 scripts/analyze_v3.py --phase confirm --nboot 2000` |
| Dose–response control (H8) | `python3 scripts/analyze_v5.py --phase explore\|confirm --nboot 2000` |
| Hypotension × 3 databases (H9) | `python3 scripts/analyze_v6.py --phase explore\|confirm --nboot 2000` |
| SPRU few-label repair (H12–H14) | `python3 scripts/analyze_v7.py --phase explore\|confirm --nboot 2000` |
| Leakage check (G8) | `python3 scripts/leakage_check.py` |
| Integrity audit (G11) | `python3 scripts/audit_numbers.py` |

## 5. Reproducibility test (G9)
```bash
bash scripts/repro_check.sh       # fresh clone -> rebuild caches -> re-run E6 analysis + re-train one model
```
This writes `results/repro_check.json`, which records:
- the split md5;
- whether the re-run E6 table and JSON are byte-identical to the committed ones;
- the maximum absolute difference between the re-trained predictions and the committed ones.

## Licences
- PhysioNet/CinC 2019: CC BY 4.0.
- PhysioNet 2012 challenge: see its PhysioNet page (recorded as UNVERIFIED in `HANDOFF.md`).
- No patient data is committed.
