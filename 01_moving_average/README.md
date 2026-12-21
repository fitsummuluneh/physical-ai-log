# 01 — Noisy Sensor vs. Moving Average

Simulated a drone distance sensor that jumps from 10m to 15m at step 100, then tested a 5-step moving average filter.

- **Raw RMSE:** 0.506
- **Smooth RMSE:** 0.415

chart.png

## What I Learned
"Sensors are always noisy so we can't trust raw readings 100%, but blindly averaging the last 5 readings makes the robot react late when the real distance suddenly jumps (step 100).
