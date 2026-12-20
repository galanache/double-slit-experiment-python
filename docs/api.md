# API reference

Generated from the current application source and its docstrings. This reference lists the functions and methods defined by the project, including internal widget handlers.

## main.py

Entry point for the desktop double-slit simulator.

### `main`

[Source](../main.py#L8)

```python
main()
```

Create the Tk window and listen for user events.

## app.py

Desktop controls and animation for the double-slit experiment.

### Class `ExperimentApp`

Connect user input and the animation timer to the simulation model.

### `ExperimentApp.__init__`

[Source](../app.py#L48)

```python
__init__(self, root: tk.Tk)
```

Create the controls and display the default experiment.

### `ExperimentApp._style`

[Source](../app.py#L80)

```python
_style(self, root)
```

Set a consistent dark palette for the window and ttk controls.

### `ExperimentApp.show_help`

[Source](../app.py#L104)

```python
show_help(self)
```

Open or raise the scrollable guide to experiment controls and results.

### `ExperimentApp._build_controls`

[Source](../app.py#L128)

```python
_build_controls(self, panel)
```

Build settings, controls for detection, and the status display.

### `ExperimentApp._build_views`

[Source](../app.py#L166)

```python
_build_views(self, panel)
```

Lay out the 3D apparatus above the reference intensity plot.

### `ExperimentApp._reset_view`

[Source](../app.py#L188)

```python
_reset_view(self)
```

Restore the initial camera orientation.

### `ExperimentApp._toggle_comparison`

[Source](../app.py#L192)

```python
_toggle_comparison(self)
```

Switch the plot and label the newly displayed quantity.

### `ExperimentApp._redraw`

[Source](../app.py#L202)

```python
_redraw(self)
```

Synchronize the two views with the current simulation.

### `ExperimentApp._update_count`

[Source](../app.py#L208)

```python
_update_count(self)
```

Display total detections, including hits older than the visible history.

### `ExperimentApp.apply_settings`

[Source](../app.py#L215)

```python
apply_settings(self, event=None)
```

Validate pending entries; replace the model only for a valid new setup.

### `ExperimentApp._single_hit`

[Source](../app.py#L231)

```python
_single_hit(self)
```

Add a single localized hit to the screen.

### `ExperimentApp.clear`

[Source](../app.py#L237)

```python
clear(self)
```

Clear the detector and update both the image and the count.

### `ExperimentApp.toggle_run`

[Source](../app.py#L242)

```python
toggle_run(self)
```

Start the detection timer or pause an active run.

### `ExperimentApp.pause`

[Source](../app.py#L250)

```python
pause(self)
```

Cancel any pending frame and leave the existing hits visible.

### `ExperimentApp._tick`

[Source](../app.py#L257)

```python
_tick(self)
```

Generate one frame of detections and put the next frame on the Tk queue.

### `ExperimentApp.close`

[Source](../app.py#L265)

```python
close(self)
```

Stop the timer and close the window.

## scene.py

Tk views for the 3D apparatus and the theoretical intensity curve.

### Class `BenchView`

Draw the apparatus and project detections onto its screen.

### `BenchView.__init__`

[Source](../scene.py#L28)

```python
__init__(self, parent)
```

Create a canvas with draggable camera controls.

### `BenchView._begin_drag`

[Source](../scene.py#L40)

```python
_begin_drag(self, event)
```

Record the pointer position at the start of a drag.

### `BenchView._drag`

[Source](../scene.py#L44)

```python
_drag(self, event)
```

Rotate by the pointer displacement since the previous event.

### `BenchView.reset_camera`

[Source](../scene.py#L51)

```python
reset_camera(self)
```

Return to the initial view without changing the experiment.

### `BenchView.show`

[Source](../scene.py#L56)

```python
show(self, model: Simulation, prediction_visible: bool)
```

Display a model and choose whether to color the screen by intensity.

### `BenchView._fit_view`

[Source](../scene.py#L62)

```python
_fit_view(self)
```

Fit the projected bench to the viewport, including top and bottom views.

### `BenchView._project`

[Source](../scene.py#L74)

```python
_project(self, point: Point3D) -> tuple[float, float]
```

Map one 3D point to a pixel using the current fitted projection.

### `BenchView._line`

[Source](../scene.py#L80)

```python
_line(self, start: Point3D, end: Point3D, **style)
```

Draw a world-space segment with the supplied Canvas styling.

### `BenchView._panel`

[Source](../scene.py#L84)

```python
_panel(self, x, left, right, bottom, top, **style)
```

Draw a rectangular surface perpendicular to the optical axis.

### `BenchView._label`

[Source](../scene.py#L90)

```python
_label(self, text: str, position: Point3D)
```

Place an apparatus label at a projected world position.

### `BenchView._draw_plate`

[Source](../scene.py#L94)

```python
_draw_plate(self)
```

Draw the barrier as separate panels, leaving real gaps for the slits.

### `BenchView._draw_detector`

[Source](../scene.py#L111)

```python
_draw_detector(self)
```

Draw the detector surface, optional intensity bands and recent hits.

### `BenchView._draw_source`

[Source](../scene.py#L131)

```python
_draw_source(self)
```

Draw the source and its illumination axis up to the slit plate.

### `BenchView._screen_x`

[Source](../scene.py#L136)

```python
_screen_x(self) -> float
```

Map physical screen distance to a visible distance on the bench.

### `BenchView.add_hit`

[Source](../scene.py#L140)

```python
add_hit(self, hit: tuple[float, float])
```

Paint one incoming detection and discard the oldest visible dot if needed.

### `BenchView.repaint`

[Source](../scene.py#L150)

```python
repaint(self)
```

Redraw the fixed geometry and all visible dots for the current camera.

### Class `ProfileView`

Plot relative intensity or compare observed and expected detections.

### `ProfileView.__init__`

[Source](../scene.py#L175)

```python
__init__(self, parent)
```

Create a resizable plot, starting with theoretical intensity.

### `ProfileView.show`

[Source](../scene.py#L182)

```python
show(self, model: Simulation)
```

Use the same simulation for both graph modes.

### `ProfileView.toggle_comparison`

[Source](../scene.py#L187)

```python
toggle_comparison(self)
```

Switch between the intensity plot and the detection-count comparison.

### `ProfileView.refresh_hits`

[Source](../scene.py#L192)

```python
refresh_hits(self)
```

Redraw the chart after detections when the counts are visible.

### `ProfileView.repaint`

[Source](../scene.py#L197)

```python
repaint(self)
```

Draw a shared position axis and the selected detector data.

### `ProfileView._legend`

[Source](../scene.py#L233)

```python
_legend(self, left: int)
```

Label the bars and curve in the count comparison.

## simulation.py

Validate experiment settings and sample detections from the intensity profile.

### Class `Settings`

Physical parameters in their display units.

### `Settings.__post_init__`

[Source](../simulation.py#L36)

```python
__post_init__(self)
```

Check individual ranges and require two non-overlapping slits.

### `Settings.from_text`

[Source](../simulation.py#L48)

```python
from_text(cls, entries: dict[str, str], mode: SlitMode) -> 'Settings'
```

Parse all named fields and reject missing, malformed or invalid values.

Accept a decimal point or comma. Raise ValueError with the field label
when an entry cannot be used to construct valid settings.

### Class `Simulation`

Maintain the theoretical profile, detection counts and recent hits.

### `Simulation.__init__`

[Source](../simulation.py#L66)

```python
__init__(self, settings: Settings, rng: Random | None=None)
```

Build intensity weights for validated settings and an optional RNG.

Supply a seeded Random instance to reproduce a sequence of detections.
Positions used by the optical equations are converted to SI units.

### `Simulation.expected_counts`

[Source](../simulation.py#L94)

```python
expected_counts(self) -> tuple[float, ...]
```

Return the expected count per histogram bin for the observed sample size.

### `Simulation.detect`

[Source](../simulation.py#L98)

```python
detect(self) -> tuple[float, float]
```

Record one hit with both screen coordinates in the interval [-1, 1].

### `Simulation.clear`

[Source](../simulation.py#L110)

```python
clear(self)
```

Reset the detector, the histogram and the total count.

## optics.py

Far-field light intensity for one or two identical rectangular slits.

### Class `SlitMode`

Ways to combine the contributions of the two slits.

### `sinc`

[Source](../optics.py#L17)

```python
sinc(value: float) -> float
```

Return sin(value)/value, including its limit at zero.

### `phasor`

[Source](../optics.py#L22)

```python
phasor(amplitude: float, phase: float) -> WaveAmplitude
```

Resolve a signed amplitude and phase in radians into real and imaginary parts.

### `squared_magnitude`

[Source](../optics.py#L27)

```python
squared_magnitude(wave: WaveAmplitude) -> float
```

Return the intensity associated with a complex wave amplitude.

### `intensity`

[Source](../optics.py#L33)

```python
intensity(position: float, wavelength: float, slit_width: float, slit_spacing: float, distance: float, mode: SlitMode) -> float
```

Calculate relative intensity at a transverse position measured from screen center.

All lengths are in meters. Distance is the positive separation from the slit
plate to the screen. Wavelength and aperture dimensions are positive. The
central intensity with both identical slits coherent is normalized to one.

## geometry.py

Orthographic camera for the three-dimensional optical bench.

### Class `Camera`

Project world coordinates using a yaw and an elevation in degrees.

### `Camera.rotate`

[Source](../geometry.py#L18)

```python
rotate(self, dx: float, dy: float) -> 'Camera'
```

Orbit through a full turn and between the two vertical poles.

### `Camera.project`

[Source](../geometry.py#L24)

```python
project(self, point: Point3D) -> tuple[float, float]
```

Rotate a 3D point and return its horizontal and vertical coordinates.

### `Camera.to_view`

[Source](../geometry.py#L29)

```python
to_view(self, point: Point3D) -> Point3D
```

Return the rotated horizontal, vertical and toward-camera coordinates.
