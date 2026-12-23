import matplotlib.pyplot as plt
import numpy as np


np.random.seed(42)

tr = np.ones(200) * 10
tr[100:] = 15

raw = tr + np.random.normal(0, 0.5, 200)
raw_dif = np.sqrt(np.mean((raw - tr) ** 2))

smooth = np.zeros(200)
for i in range(len(smooth)):
  smooth[i] = np.mean(raw[max(0, i - 4) : i + 1])
smooth_dif = np.sqrt(np.mean((smooth - tr) ** 2))

kalman = np.zeros(200)
current_pos = raw[0]  # Your starting guess
kalman[0] = current_pos  # Record initial guess at step 0

P = 1.0  # Your doubt (how unsure you are about current_pos)
Q = 0.05  # Change speed (how much the real drone can move each step)
R = 0.25  # Sensor doubt (how noisy your sensor is: 0.5^2 = 0.25)

# Start loop at step 1 to avoid double-updating raw[0]
for x in range(1, len(kalman)):
  # 1. Time passes, so your doubt grows slightly
  P = P + Q

  # 2. Kalman Gain: How much to trust the sensor vs. your guess (0.0 to 1.0)
  K = P / (P + R)

  # 3. Update your position by moving a fraction (K) across the gap
  current_pos = current_pos + K * (raw[x] - current_pos)

  # 4. Shrink your doubt because you just got fresh sensor data
  P = (1 - K) * P

  kalman[x] = current_pos

kalman_dif = np.sqrt(np.mean((kalman - tr) ** 2))
print(f"Raw:{raw_dif:.3f}\nSmooth:{smooth_dif:.3f}\nKalman:{kalman_dif:.3f}")

plt.figure(figsize=(10, 5))
plt.plot(raw, label=f"Raw noisy sensor (RMSE: {raw_dif:.3f})", alpha=0.5)
plt.plot(
    smooth, label=f"5-step moving average (RMSE: {smooth_dif:.3f})", linewidth=1.8
)
plt.plot(
    kalman, label=f"1D Kalman filter (RMSE: {kalman_dif:.3f})", linewidth=2.2
)
plt.plot(tr, label="True distance", linestyle="--", color="black")
plt.xlabel("Step")
plt.ylabel("Distance (m)")
plt.title("Raw vs. Moving Average vs. 1D Kalman Filter")
plt.legend()
plt.tight_layout()
plt.savefig("chart.png", dpi=150)
plt.show()
