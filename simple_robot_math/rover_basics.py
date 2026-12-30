import numpy as np

# ==========================================
# 1. Coordinates & Waypoint Navigation
# ==========================================
current_pos = np.array([1, 3])
charger_pos = np.array([2, 5])

move_vector = charger_pos - current_pos
distance_to_goal = np.linalg.norm(move_vector)
updated_pos = current_pos + move_vector

print("--------------------------------------")
print(f"Robot Current Position: {current_pos}")
print(f"Steps Needed (x, y):    {move_vector}")
print(f"Straight-Line Distance: {distance_to_goal:.2f}")
print(f"Robot Moving -> New Position: {updated_pos}")

# ==========================================
# 2. Array Inspection, Indexing & Slicing
# ==========================================
print("\n-------------------------------------")
sensor_readings = np.array([5, 7, 2, 1, 3])

print(f"Array:      {sensor_readings}")
print(f"Data Type:  {sensor_readings.dtype}")
print(f"Shape:      {sensor_readings.shape}")
print(f"Dimensions: {sensor_readings.ndim}")
print(f"Middle Slice [1:4]: {sensor_readings[1:4]}")
print(f"Last Reading [-1]:  {sensor_readings[-1]}")

# ==========================================
# 3. Sensor Noise & Stability Filtering
# ==========================================
print("\n-------------------------------------")
steady_sensor = np.array([20, 21, 19])
noisy_sensor = np.array([27, 33, 12])

sensor_jitter = np.std(noisy_sensor)

print(f"Steady Sensor Avg: {np.mean(steady_sensor):.2f}")
print(f"Noisy Sensor Avg:  {np.mean(noisy_sensor):.2f}")

if sensor_jitter < 3:
    print(f"Sensor stable. Accepting data: {noisy_sensor}")
else:
    print(f"Sensor Jitter (Std Dev): {sensor_jitter:.2f}")
    print("Warning: Sensor is shaking — ignoring readings.")

# ==========================================
# 4. 2D Matrix & Grid Operations
# ==========================================
print("\n-------------------------------------")
grid_a = np.array([[1, 3],
                   [2, 5]])
grid_b = np.array([[0, 2],
                   [2, 3]])

scaled_grid = grid_a * 2
grid_diff = grid_a - grid_b
transposed_grid = grid_a.T
matrix_product = grid_a @ grid_b

print(f"Original Grid A:\n{grid_a}")
print(f"Scaled Grid (A * 2):\n{scaled_grid}")
print(f"Grid Difference (A - B):\n{grid_diff}")
print(f"Transposed Grid (A.T):\n{transposed_grid}")
print(f"Matrix Multiplication (A @ B):\n{matrix_product}")
