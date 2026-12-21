import matplotlib.pyplot as plt
import numpy as np

# 1. True distance (10m, then sudden jump to 15m at step 100)
tr = np.ones(200) * 10.0
tr[100:] = 15.0

# 2. Raw noisy sensor readings
raw = tr + np.random.normal(0, 0.5, 200)
raw_rmse = np.sqrt(np.mean((raw - tr) ** 2))

# 3. 5-step moving average filter
smooth = np.zeros(200)
for i in range(200):
  smooth[i] = np.mean(raw[max(0, i - 4) : i + 1])
smooth_rmse = np.sqrt(np.mean((smooth - tr) ** 2))

# 4. Print scores
print("Raw RMSE:", np.round(raw_rmse, 3))
print("Smooth RMSE:", np.round(smooth_rmse, 3))

# 5. Plot and save chart
plt.figure(figsize=(10, 5))
plt.plot(raw, label="Raw noisy sensor", alpha=0.6)
plt.plot(smooth, label="5-step moving average", linewidth=2)
plt.plot(tr, label="True distance", linestyle="--", color="black")
plt.xlabel("Step")
plt.ylabel("Distance (m)")
plt.title("Noisy Sensor vs. Moving Average (Lag at Step 100)")
plt.legend()
plt.tight_layout()
plt.savefig("chart.png", dpi=150)
plt.show()
