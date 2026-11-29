#!/usr/bin/env bash
# G9 reproducibility test: fresh git clone + README commands reproduce key tables.
# 1) clone the pushed branch into a temp dir; 2) link the (git-ignored) raw data; 3) rebuild caches (split md5 check);
# 4) re-run the frozen E6 analysis from committed predictions and diff the table/JSON against the committed ones;
# 5) re-train one confirmation model (E6 LightGBM A_MICU seed 100) from raw data and compare its predictions.
# Usage (from project/): bash scripts/repro_check.sh [branch]   -> writes results/repro_check.json
set -euo pipefail
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2   # results were produced with 2 threads per job; LR (lbfgs) output depends on BLAS thread count (D48)
cd "$(dirname "$0")/.."
PROJ=$(pwd); BR=${1:-$(git rev-parse --abbrev-ref HEAD)}
REMOTE=$(git remote get-url origin)
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
git clone -q --depth 1 -b "$BR" "$REMOTE" "$W/repo"
C="$W/repo/project"; COMMIT=$(git -C "$W/repo" rev-parse --short HEAD)
mkdir -p "$C/data"; ln -s "$PROJ/data/raw" "$C/data/raw"
cd "$C"
python3 scripts/prepare_data.py > "$W/prep.log" 2>&1
MD5=$(md5sum data/processed/splits_v1.csv | cut -d' ' -f1)
cp results/analysis/E6_confirm_test.json "$W/E6_ref.json"; cp tables/E6_confirm_test_transport.md "$W/E6_ref.md"
python3 scripts/analyze_transport.py --experiment E6_confirm --split test --nboot 2000 > "$W/an.log" 2>&1
T_OK=$(cmp -s tables/E6_confirm_test_transport.md "$W/E6_ref.md" && echo true || echo false)
J_OK=$(cmp -s results/analysis/E6_confirm_test.json "$W/E6_ref.json" && echo true || echo false)
# extended (round-1 R3-9e): re-run two further frozen confirmation analyses and compare the tables byte for byte
cp tables/v6_confirm.md "$W/v6_ref.md"; cp tables/v10_confirm.md "$W/v10_ref.md"
python3 scripts/analyze_v6.py --phase confirm --nboot 2000 > "$W/v6.log" 2>&1
python3 scripts/analyze_v10.py --phase confirm > "$W/v10.log" 2>&1
V6_OK=$(cmp -s tables/v6_confirm.md "$W/v6_ref.md" && echo true || echo false)
V10_OK=$(cmp -s tables/v10_confirm.md "$W/v10_ref.md" && echo true || echo false)
cp tables/v11_confirm.md "$W/v11_ref.md"; python3 scripts/analyze_v11.py --phase confirm > "$W/v11.log" 2>&1
V11_OK=$(cmp -s tables/v11_confirm.md "$W/v11_ref.md" && echo true || echo false)
J2=E15_lrharm__lr__harm__A_MICU__s100__test   # re-train one v11 job (LR + encoding repairs) from raw data
cp results/preds/$J2.npz "$W/ref2.npz"; rm -f results/$J2.json results/preds/$J2.npz
python3 -m src.train_eval --job-id $J2 --train-cell A_MICU --model lr --seed 100 --eval-split test --fixes harm --experiment E15_lrharm > "$W/train2.log" 2>&1
DP2=$(python3 -c "
import numpy as np
a=np.load('$W/ref2.npz',allow_pickle=True); b=np.load('results/preds/$J2.npz',allow_pickle=True)
print(max(float(np.max(np.abs(a[k].astype(float)-b[k].astype(float)))) for k in a.files if k.endswith('__p')))")
JID=E6_confirm__lgbm__none__A_MICU__s100__test
cp results/preds/$JID.npz "$W/ref.npz"; rm -f results/$JID.json results/preds/$JID.npz
python3 -m src.train_eval --job-id $JID --train-cell A_MICU --model lgbm --seed 100 --eval-split test --fixes none \
  --experiment E6_confirm > "$W/train.log" 2>&1
DP=$(python3 -c "
import numpy as np
a=np.load('$W/ref.npz',allow_pickle=True); b=np.load('results/preds/$JID.npz',allow_pickle=True)
print(max(float(np.max(np.abs(a[k].astype(float)-b[k].astype(float)))) for k in a.files if k.endswith('__p')))")
cat > "$PROJ/results/repro_check.json" <<EOF
{"date": "$(date -u +%FT%TZ)", "branch": "$BR", "commit": "$COMMIT",
 "split_md5": "$MD5", "split_md5_ok": $([ "$MD5" = 0883ae5b4726bdc6fbe0c41bbc4f7d6d ] && echo true || echo false),
 "E6_table_identical": $T_OK, "E6_json_identical": $J_OK, "v6_table_identical": $V6_OK, "v10_table_identical": $V10_OK, "v11_table_identical": $V11_OK, "retrain2_job": "$J2", "retrain2_max_abs_dpred": $DP2,
 "retrain_job": "$JID", "retrain_max_abs_dpred": $DP}
EOF
cat "$PROJ/results/repro_check.json"
