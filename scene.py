"""Tk views for the 3D apparatus and the theoretical intensity curve."""

import tkinter as tk
from collections import deque

from geometry import Camera, Point3D
from optics import SlitMode
from simulation import MAX_VISIBLE_HITS, Simulation

BACKGROUND = "#101923"
GRID = "#263646"
MUTED = "#a8bbce"
LIGHT = "#8ff2d1"
SOURCE_X = -3.2
PLATE_X = -0.75
FACE_HALF_WIDTH = 1.6
FACE_HALF_HEIGHT = 1.05
SCREEN_BANDS = 300


class BenchView(tk.Canvas):
    """Draw the apparatus and project detections onto its screen."""

    def __init__(self, parent):
        """Create a canvas with draggable camera controls."""
        super().__init__(parent, background=BACKGROUND, highlightthickness=0, height=355)
        self.camera = Camera()
        self.drag_origin = (0, 0)
        self.model = None
        self.prediction_visible = False
        self.hit_ids: deque[int] = deque()
        self.bind("<Configure>", lambda event: self.repaint())
        self.bind("<ButtonPress-1>", self._begin_drag)
        self.bind("<B1-Motion>", self._drag)

    def _begin_drag(self, event):
        """Record the pointer position at the start of a drag."""
        self.drag_origin = (event.x, event.y)

    def _drag(self, event):
        """Rotate by the pointer displacement since the previous event."""
        x, y = self.drag_origin
        self.camera = self.camera.rotate(event.x - x, event.y - y)
        self.drag_origin = (event.x, event.y)
        self.repaint()

    def reset_camera(self):
        """Return to the initial view without changing the experiment."""
        self.camera = Camera()
        self.repaint()

    def show(self, model: Simulation, prediction_visible: bool):
        """Display a model and choose whether to color the screen by intensity."""
        self.model = model
        self.prediction_visible = prediction_visible
        self.repaint()

    def _project(self, point: Point3D) -> tuple[float, float]:
        """Scale camera coordinates to the current canvas size."""
        width, height = self.winfo_width(), self.winfo_height()
        scale = min(width / 8.8, height / 5.3)
        x, y = self.camera.project(point)
        return width * 0.49 + x * scale, height * 0.51 - y * scale

    def _line(self, start: Point3D, end: Point3D, **style):
        """Draw a world-space segment with the supplied Canvas styling."""
        return self.create_line(*self._project(start), *self._project(end), **style)

    def _panel(self, x, left, right, bottom, top, **style):
        """Draw a rectangular surface perpendicular to the optical axis."""
        corners = ((x, left, bottom), (x, right, bottom), (x, right, top), (x, left, top))
        pixels = [value for point in corners for value in self._project(point)]
        return self.create_polygon(pixels, **style)

    def _label(self, text: str, position: Point3D):
        """Place an apparatus label at a projected world position."""
        self.create_text(*self._project(position), text=text, fill=MUTED, font=("TkDefaultFont", 11))

    def _draw_plate(self, model: Simulation):
        """Draw the barrier as separate panels, leaving real gaps for the slits."""
        half_spacing = model.settings.slit_spacing_um / 380
        half_slit = model.settings.slit_width_um / 380
        centers = [-half_spacing]
        if model.settings.mode is not SlitMode.SINGLE:
            centers.append(half_spacing)
        material = {"fill": "#40546e", "outline": "#536b86"}
        self._panel(PLATE_X, -1.5, 1.5, 0.78, 1.28, **material)
        self._panel(PLATE_X, -1.5, 1.5, -1.28, -0.78, **material)
        edge = -1.5
        for center in centers:
            self._panel(PLATE_X, edge, center - half_slit, -0.78, 0.78, **material)
            edge = center + half_slit
        self._panel(PLATE_X, edge, 1.5, -0.78, 0.78, **material)

    def _draw_screen(self, model: Simulation):
        """Draw the screen and optional bands of predicted intensity."""
        x = self._screen_x()
        self._panel(x, -FACE_HALF_WIDTH, FACE_HALF_WIDTH, -FACE_HALF_HEIGHT, FACE_HALF_HEIGHT, fill="#131e2d")
        if self.prediction_visible:
            for index in range(SCREEN_BANDS):
                position = (index + 0.5) / SCREEN_BANDS
                intensity = model.profile[int(position * len(model.profile))]
                shade = f"#{19 + int(43 * intensity):02x}{30 + int(122 * intensity):02x}{45 + int(103 * intensity):02x}"
                left = FACE_HALF_WIDTH * (2 * index / SCREEN_BANDS - 1)
                right = FACE_HALF_WIDTH * (2 * (index + 1) / SCREEN_BANDS - 1)
                self._panel(x, left, right, -FACE_HALF_HEIGHT, FACE_HALF_HEIGHT, fill=shade, outline=shade)
        self._panel(
            x, -FACE_HALF_WIDTH, FACE_HALF_WIDTH, -FACE_HALF_HEIGHT, FACE_HALF_HEIGHT,
            fill="", outline="#7191aa", width=2,
        )

    def _screen_x(self) -> float:
        """Map physical screen distance to a visible distance on the bench."""
        return 1.8 + self.model.settings.distance_m * 0.32

    def add_hit(self, hit: tuple[float, float]):
        """Paint one incoming detection and discard the oldest visible dot if needed."""
        transverse, height = hit
        x, y = self._project((self._screen_x(), transverse * FACE_HALF_WIDTH, height * FACE_HALF_HEIGHT))
        if len(self.hit_ids) == MAX_VISIBLE_HITS:
            self.delete(self.hit_ids.popleft())
        dot = self.create_oval(x - 1.3, y - 1.3, x + 1.3, y + 1.3, fill=LIGHT, outline="")
        self.hit_ids.append(dot)

    def repaint(self):
        """Redraw the fixed geometry and all visible dots for the current camera."""
        self.delete("all")
        self.hit_ids.clear()
        if self.model is None:
            return
        for transverse in (-2, -1, 0, 1, 2):
            self._line((-3.8, transverse, -1.4), (3.8, transverse, -1.4), fill=GRID)
        for longitudinal in range(-3, 5):
            self._line((longitudinal, -2, -1.4), (longitudinal, 2, -1.4), fill=GRID)
        self._line((SOURCE_X, 0, 0), (PLATE_X, 0, 0), fill=LIGHT, dash=(4, 5), width=2)
        self._line((SOURCE_X - 0.45, 0, 0), (SOURCE_X, 0, 0), fill=LIGHT, width=8, capstyle="round")
        self._draw_plate(self.model)
        self._draw_screen(self.model)
        for hit in self.model.hits:
            self.add_hit(hit)
        self._label("Source", (SOURCE_X, 0, 0.45))
        self._label("Slit plate", (PLATE_X, 0, 1.62))
        self._label("Detector screen", (self._screen_x(), 0, 1.65))


class ProfileView(tk.Canvas):
    """Plot theoretical intensity against transverse detector position."""

    def __init__(self, parent):
        """Create a resizable plot with a common intensity scale for all modes."""
        super().__init__(parent, background=BACKGROUND, highlightthickness=0, height=180)
        self.model = None
        self.bind("<Configure>", lambda event: self.repaint())

    def show(self, model: Simulation):
        """Select the theoretical profile to plot."""
        self.model = model
        self.repaint()

    def repaint(self):
        """Draw axes, calibrated tick labels and the intensity curve."""
        self.delete("all")
        if self.model is None or self.winfo_width() < 90:
            return
        left, right = 42, self.winfo_width() - 24
        top, bottom = 16, self.winfo_height() - 40
        for value in (0, 0.5, 1):
            y = bottom - value * (bottom - top)
            self.create_line(left, y, right, y, fill=GRID)
            self.create_text(left - 9, y, text=f"{value:g}", fill=MUTED, anchor="e")
        span = self.model.settings.half_span_mm
        for value in (-1, -0.5, 0, 0.5, 1):
            x = left + (value + 1) * (right - left) / 2
            self.create_line(x, top, x, bottom + 3, fill=GRID)
            self.create_text(x, bottom + 13, text=f"{value * span:g}", fill=MUTED)
        self.create_text((left + right) / 2, bottom + 29, text="Screen position (mm)", fill=MUTED)
        points = []
        for index, intensity in enumerate(self.model.profile):
            x = left + (index + 0.5) * (right - left) / len(self.model.profile)
            points.extend((x, bottom - intensity * (bottom - top)))
        self.create_line(points, fill=LIGHT, width=2)
