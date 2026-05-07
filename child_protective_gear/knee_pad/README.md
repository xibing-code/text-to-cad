# Children's Adjustable Cycling Knee Pad (Parametric build123d)

This folder contains a parametric `build123d` source model for a child-sized
protective cycling knee pad shell with smooth edges, side strap slots, and
front ventilation openings.

## Files

- `knee_pad.py` - source generator for the knee pad geometry.

## Design intent

- Overall shell envelope: **120 mm x 85 mm**
- Nominal shell thickness parameter: **3 mm**
- Rounded shell profile (no sharp corners)
- Two horizontal strap slots on each side
  - Slot size target: approximately **28 mm x 6 mm**
- Front ventilation pattern using staggered circular holes (honeycomb-like)

## Parameters

Edit the variables near the top of `knee_pad.py` to customize:

- Overall length/width
- Shell thickness and dome shape
- Strap slot size/placement
- Vent hole radius and grid spacing

## Run locally on Windows

1. Install Python 3.11+.
2. Open **PowerShell** in the repository root.
3. (Recommended) Create and activate a virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Install CAD dependencies:
   ```powershell
   pip install build123d cadquery-ocp
   ```
5. Run the script to export STEP/STL:
   ```powershell
   python child_protective_gear/knee_pad/knee_pad.py
   ```
6. Generated outputs:
   - `child_protective_gear/knee_pad/knee_pad.step`
   - `child_protective_gear/knee_pad/knee_pad.stl`

## Notes

- This repository run intentionally avoids executing CAD code in cloud-constrained
  environments.
- Export lines are included in the script under the `if __name__ == "__main__":`
  block for local execution.
