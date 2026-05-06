# Milky Way Spiral Visualization

A Python script that generates a visualization of the Milky Way galaxy's spiral structure using a logarithmic spiral model.

## Description

This script simulates the spiral arms of the Milky Way galaxy by generating stars along logarithmic spirals with added noise for realism. It includes:
- Multiple spiral arms (configurable)
- Central galactic bulge
- Scatter to simulate star distribution
- Visualization using matplotlib

## Features

- Adjustable parameters for experimentation:
  - Number of spiral arms
  - Spiral tightness
  - Scale factor
  - Maximum winding angle
  - Number of stars per arm
  - Noise scale
  - Bulge stars count

## Requirements

- Python 3.x
- numpy
- matplotlib

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/AdityaBunna07/milkyway-spiral-.git
   cd milkyway-spiral-
   ```

2. Install dependencies:
   ```bash
   pip install numpy matplotlib
   ```

## Usage

Run the script:
```bash
python "milkyway spiral.py"
```

The script will generate a `milky_way_spiral.png` image file with the visualization.

## Parameters

You can modify the parameters at the top of the script to experiment with different configurations:

- `n_arms`: Number of spiral arms (default: 4)
- `b`: Tightness of the spiral (smaller = tighter, default: 0.3)
- `a`: Scale factor (default: 0.5)
- `theta_max`: Maximum winding angle (default: 4 * π)
- `n_stars_per_arm`: Stars per arm (default: 3000)
- `noise_scale`: Scatter width factor (default: 0.15)
- `bulge_stars`: Stars in central bulge (default: 2000)

## Output

The script saves a high-resolution PNG image (`milky_way_spiral.png`) showing:
- White dots for spiral arm stars
- Yellowish dots for central bulge stars
- A yellow star marker at the galactic center

## License

This project is open source. Feel free to use and modify.