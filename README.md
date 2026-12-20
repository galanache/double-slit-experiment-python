# Double Slit Experiment

A Python desktop simulator for Young's double-slit experiment. Each photon detection appears as a point on a 3D detector. Over many detections, the points form the interference pattern predicted by the wave model.

![Interference pattern on the detector in the 3D optical bench](docs/screenshots/01-interference.png)

## Run the application

You need Python 3.11 or later with Tkinter and a graphical desktop session. The application uses the Python standard library. The tested configuration is macOS with Python 3.14 and Tk 9.

Clone the repository or extract its ZIP, then open the project folder.

```bash
git clone https://github.com/galanache/double-slit-experiment-python.git
cd double-slit-experiment-python
```

**PyCharm**

1. Select **File → Open** and open the project folder.
2. Select a Python 3.11+ interpreter with Tkinter in **Settings → Project → Python Interpreter**.
3. Open `main.py` and select **Run 'main'**.

**Terminal**

On macOS or Linux, run `python3 -m tkinter` to verify Tkinter, close the test window, and run `python3 main.py`. On Windows, use `py -3 -m tkinter` and `py -3 main.py`. If Tkinter is missing, install Tcl/Tk support for the interpreter you selected. On Linux, this is commonly available as the distribution's `python3-tk` or `python3-tkinter` package.

## Try the experiment

1. Click **Add one** to see a single detection, then **Start** to build up a pattern at the selected rate. **Pause** holds the result, and **Clear** resets the screen and counts.
2. Click **Compare detections** to see the observed histogram and the model's expected counts for that run. Use **Show relative intensity** to return to the theoretical curve.
3. Select **One slit · diffraction** or **Two slits · distinguishable paths**, then click **Apply settings** to compare the patterns.
4. Drag the bench to orbit through 360° or view it from above and below. **Reset view** restores the starting angle. **Show predicted fringes** colors the detector by intensity.
5. Click **Help** for a guide to all controls. The [illustrated user manual](docs/manual.md) covers the same workflows in Romanian.

| Input | Accepted values |
| --- | --- |
| Wavelength | 380–750 nm |
| Slit width | 10–140 µm |
| Slit center spacing | 50–400 µm, larger than the slit width |
| Slit plate to screen distance | 0.5–5 m |
| Screen half-width | 5–30 mm |
| Detection rate | 25, 100, 250 or 500 detections per second |

Fields accept decimal points and commas. Apply with **Apply settings** or **Enter** from a field. Invalid input is reported in the panel. Applying a changed, valid configuration pauses the run and clears detections.

## Model and architecture

| Layer | Files | Responsibility |
| --- | --- | --- |
| Presentation | `main.py`, `app.py`, `scene.py` | Tk window, controls, 3D view, chart and help |
| Services | `simulation.py` | Input validation, weighted sampling and detection history |
| Mathematics | `optics.py`, `geometry.py` | Complex amplitudes, Fraunhofer optics and orthographic projection |

The optical model uses the analytic far-field approximation for identical rectangular slits. Each slit contributes a wave amplitude with a finite-width diffraction envelope. The coherent mode adds the real and imaginary components before measuring the squared magnitude. The distinguishable-path mode adds the two intensities. The intensity of the central coherent maximum defines the value 1 for all three configurations.

The simulator samples transverse detection positions on the visible screen from 801 intensity intervals. The vertical distribution is uniform under the long-slit approximation. The histogram groups detections into 89 bins. The expected count in a bin is its probability multiplied by the number of detections in the current run. The graph includes every detection, and the 3D detector displays the most recent 1,800 dots. Scene dimensions are schematic. Changing the camera does not affect the optical calculations.

[OpenStax on Young's experiment](https://openstax.org/books/university-physics-volume-3/pages/3-1-youngs-double-slit-interference) · [OpenStax on finite-width slits](https://openstax.org/books/university-physics-volume-3/pages/4-3-double-slit-diffraction)

## Run tests and verify coverage

The unit tests run without a Tk window. Integration tests exercise real Tk widgets and require a graphical desktop session.

Create a virtual environment and activate it with your platform's command.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, use `py -3 -m venv .venv` and `.\.venv\Scripts\Activate.ps1`. Then run these commands from the project folder.

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p test_model.py -v
python -m coverage run --branch --source=main,app,scene,geometry,simulation,optics -m unittest discover -s tests -v
python -m coverage report -m --fail-under=99
python -m coverage json -o docs/coverage.json
```

[Coverage summary](docs/acoperire.txt) · [Line and branch detail](docs/coverage.json) · [API reference](docs/api.md)

The [annotated source guide](docs/cod-explicat.md) documents the first 3D release. The API reference describes the current code.
