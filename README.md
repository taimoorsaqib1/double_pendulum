Double Pendulum Simulation
=========================

A simple double-pendulum physics simulation with a small visual polish (gradient background, fading trail, shadows). The simulation supports a mobile-like portrait window and a configurable speed/time-scale.

Requirements
------------
- Python 3.8+
- See `requirements.txt` for the exact dependency to install.

Install
-------
Create a virtual environment (recommended) and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate; pip install -r requirements.txt
```

Run
---
From the project folder:

```powershell
python .\main.py
```

Configuration & Tuning
----------------------
- TIME_SCALE: change the simulation speed multiplier near the top of `main.py`.
- MOBILE: set `MOBILE = True` or `False` at the top of `main.py` to use portrait (mobile) or desktop window sizes.
- DAMPING: small damping on angular velocities to stabilize the sim.
- ORIGIN_Y: pivot vertical position is based on `ORIGIN_Y = int(HEIGHT * 0.15)` when in mobile mode; edit to move pivot up/down.

Tips
----
- If the window is slow, pre-render the gradient background or reduce trail length in `main.py`.
- To change bob appearance, tweak the circle colors and radii.

License
-------
MIT License — feel free to modify and share.

Contact
-------
Created/edited locally. If you want, I can help push this project to your GitHub repository.
