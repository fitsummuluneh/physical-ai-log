# 02 — 1D Kalman Filter

Coded a 1D Kalman filter from scratch in Python (no `if` hacks, real `P`, `Q`, `R`, `K` updates) and tested it against a 5-step moving average on the same noisy 10m → 15m jump data.

- **Raw RMSE:** 0.489
- **Moving Average RMSE:** 0.414
- **1D Kalman Filter RMSE:** 0.347

chart.png

## What I Learned
When R is higher, the filter trusts the sensor less, so it stays smoother but reacts slower to jumps. The Kalman filter beat the moving average (0.347 vs 0.414) because it weighs its own doubt against the sensor noise instead of just averaging the last 5 readings.
