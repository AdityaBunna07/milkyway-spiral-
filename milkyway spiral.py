import numpy as np
import matplotlib.pyplot as plt

# === PARAMETERS (adjust these to experiment) ===
n_arms = 4              # Number of spiral arms
b = 0.3                 # Tightness (smaller = tighter spiral)
a = 0.5                 # Scale factor
theta_max = 4 * np.pi   # How far the spiral winds
n_stars_per_arm = 3000  # Stars per arm
noise_scale = 0.15      # Base scatter width
bulge_stars = 2000      # Stars in central bulge

# === GENERATE SPIRAL ARM STARS ===
np.random.seed(42)
all_x, all_y = [], []

for i in range(n_arms):
    # Angular offset for this arm
    phase = 2 * np.pi * i / n_arms
    
    # Random angles along the spiral
    theta = np.random.uniform(0, theta_max, n_stars_per_arm)
    
    # Logarithmic spiral radius
    r = a * np.exp(b * theta)
    
    # Add perpendicular scatter (increases with radius)
    scatter = np.random.normal(0, noise_scale * r)
    r_noisy = r + scatter
    
    # Convert to Cartesian with phase offset
    x = r_noisy * np.cos(theta + phase)
    y = r_noisy * np.sin(theta + phase)
    
    all_x.extend(x)
    all_y.extend(y)

# === GENERATE CENTRAL BULGE ===
bulge_r = np.random.exponential(0.8, bulge_stars)
bulge_theta = np.random.uniform(0, 2 * np.pi, bulge_stars)
bulge_x = bulge_r * np.cos(bulge_theta)
bulge_y = bulge_r * np.sin(bulge_theta)

# === PLOTTING ===
fig, ax = plt.subplots(figsize=(10, 10), facecolor='black')
ax.set_facecolor('black')

# Plot spiral arm stars
ax.scatter(all_x, all_y, s=0.3, c='white', alpha=0.6)

# Plot bulge stars (slightly larger, yellowish)
ax.scatter(bulge_x, bulge_y, s=0.5, c='#FFE4B5', alpha=0.8)

# Mark galactic center
ax.scatter([0], [0], s=50, c='yellow', marker='*', zorder=5)

ax.set_xlim(-25, 25)
ax.set_ylim(-25, 25)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Milky Way Spiral Structure (Logarithmic Spiral Model)', 
             color='white', fontsize=14, pad=20)

plt.tight_layout()
plt.savefig('milky_way_spiral.png', dpi=150, facecolor='black')
plt.show()
