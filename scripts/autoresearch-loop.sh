#!/bin/bash

# autoresearch loop: Run N iterations, keep best result
# Usage: ./scripts/autoresearch-loop.sh [target_script]
set -e # Exit on error

ITERATIONS=20
RESULTS_DIR="autoresearch-results"
BASELINE_FILE="${RESULTS_DIR}/baseline.txt"
RESULTS_JSON="${RESULTS_DIR}/results.json"
BEST_FILE="${RESULTS_DIR}/best-result.txt"

MEASURE_SCRIPT=${1:-"scripts/measure-map-performance.py"}

# Setup results directory
mkdir -p $RESULTS_DIR

# Activate virtualenv and set PYTHONPATH
source .venv-wsl/bin/activate || true
export PYTHONPATH=.

echo "╔════════════════════════════════════════════╗"
echo "║ autoresearch Optimization Loop             ║"
echo "║ Target: $MEASURE_SCRIPT "
echo "║ Iterations: $ITERATIONS                    ║"
echo "╚════════════════════════════════════════════╝"
echo ""

# Measure baseline (iteration 0)
echo "[1/3] Measuring baseline performance..."
BASELINE=$(python3 $MEASURE_SCRIPT 0 | python3 -c "import sys, json; print(json.load(sys.stdin)['elapsed_seconds'])")
echo "✅ Baseline: ${BASELINE}s"
echo "$BASELINE" > $BASELINE_FILE

# Initialize results JSON
echo "[" > $RESULTS_JSON

# Run iterations
echo ""
echo "[2/3] Running autoresearch loop ($ITERATIONS iterations)..."
BEST_TIME=$BASELINE
BEST_ITERATION=0

for i in $(seq 1 $ITERATIONS); do
    pct=$((i * 100 / ITERATIONS))
    printf "[%3d%%] Iteration %2d/%d... " "$pct" "$i" "$ITERATIONS"

    # Run measurement
    RESULT=$(python3 $MEASURE_SCRIPT $i)
    TIME=$(echo "$RESULT" | python3 -c "import sys, json; print(json.load(sys.stdin)['elapsed_seconds'])" 2>/dev/null || echo "null")

    if [ "$TIME" = "null" ]; then
        echo "❌ FAILED"
        echo "$RESULT," >> $RESULTS_JSON
        continue
    fi

    # Format time
    TIME_NUM=$(echo "$TIME" | cut -d. -f1,2)

    # Check if improvement
    if (( $(echo "$TIME < $BEST_TIME" | bc -l) )); then
        IMPROVEMENT=$(echo "scale=2; (($BEST_TIME - $TIME) / $BEST_TIME) * 100" | bc)
        printf "✅ %ss (improved %.1f%% from best)\n" "$TIME_NUM" "$IMPROVEMENT"
        BEST_TIME=$TIME
        BEST_ITERATION=$i
    else
        DIFF=$(echo "scale=4; $TIME - $BASELINE" | bc)
        printf "⏱️  %ss (vs baseline)\n" "$TIME_NUM"
    fi

    # Append to results
    echo "$RESULT," >> $RESULTS_JSON
done

# Close JSON
echo "{\"final\": true}]" >> $RESULTS_JSON

# Calculate final improvement
echo ""
echo "[3/3] Results Summary"
echo "────────────────────────────────────────────"
IMPROVEMENT=$(echo "scale=2; (($BASELINE - $BEST_TIME) / $BASELINE) * 100" | bc)
echo "Baseline time: ${BASELINE}s"
echo "Best time: ${BEST_TIME}s (iteration $BEST_ITERATION)"
echo "Improvement: ${IMPROVEMENT}%"
echo "────────────────────────────────────────────"
echo ""
echo "✅ autoresearch complete!"
echo "📊 Results saved to: $RESULTS_JSON"
echo "📈 Best result in iteration: $BEST_ITERATION"
echo ""

# Save best result summary
cat > $BEST_FILE <<EOF
AUTORESEARCH RESULTS - target $MEASURE_SCRIPT
Baseline: ${BASELINE}s
Best: ${BEST_TIME}s
Iteration: $BEST_ITERATION
Improvement: ${IMPROVEMENT}%
Date: $(date)
EOF

echo "Next: Claude Code will implement the best optimization from iteration $BEST_ITERATION"
