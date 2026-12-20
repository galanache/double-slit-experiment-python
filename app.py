"""Desktop controls and animation for the double-slit experiment."""

import tkinter as tk
from tkinter import ttk

from optics import SlitMode
from scene import BenchView, ProfileView
from simulation import FIELDS, MAX_VISIBLE_HITS, Settings, Simulation

FRAME_MS = 40
RATES = (25, 100, 250, 500)
MODES = tuple(SlitMode)
WINDOW = "#0b111a"
PANEL = "#172232"
TEXT = "#eef5fc"
ACCENT = "#8ff2d1"
MUTED = "#a8bbce"
ERROR = "#ffc2a3"

HELP_TEXT = """SET UP THE EXPERIMENT
Set the wavelength (380–750 nm), slit width (10–140 µm), slit spacing
(50–400 µm), screen distance (0.5–5 m) and screen half-width (5–30 mm).
The slit width must be smaller than the spacing. Choose a slit configuration,
then click Apply settings or press Enter in a field. A changed setup pauses
the run and clears detections. If a value is invalid, follow the validation
message and apply the settings again.

COMPARE THE SLIT CONFIGURATIONS
Two coherent slits produce interference fringes. One slit produces a broader
diffraction pattern. With distinguishable paths, the two slit intensities
add and the narrow interference fringes disappear.

RECORD DETECTIONS
Select a detection rate and click Start or Pause. Add one records a single
hit. Clear resets the counter, histogram and screen. The 3D screen displays
the latest 1,800 dots and the histogram includes every hit in the current run.

INSPECT THE RESULTS
Drag the bench to orbit in any direction. Reset view restores the camera.
Show predicted fringes overlays the intensity on the detector. Compare
detections switches the plot to observed counts and the theoretical
expectation for the same total. Show relative intensity returns to theory."""


class ExperimentApp(ttk.Frame):
    """Connect user input and the animation timer to the simulation model."""

    def __init__(self, root: tk.Tk):
        """Create the controls and display the default experiment."""
        self._style(root)
        super().__init__(root, padding=16)
        root.title("Double Slit Experiment")
        root.geometry("1140x760")
        root.minsize(890, 680)
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.root = root
        self.pack(fill="both", expand=True)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)
        self.model = Simulation(Settings())
        self.timer = None
        self.help_window = None
        self.entries = {}
        self.prediction = tk.BooleanVar(self, value=False)
        self.status = tk.StringVar(self)
        self.count = tk.StringVar(self)

        title = ttk.Label(self, text="Double Slit Experiment", style="Title.TLabel")
        title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))
        self.help_button = ttk.Button(self, text="Help", command=self.show_help)
        self.help_button.grid(row=0, column=1, sticky="e", pady=(0, 14))
        sidebar = ttk.Frame(self, padding=16, style="Panel.TFrame")
        sidebar.grid(row=1, column=0, sticky="ns", padx=(0, 14))
        self._build_controls(sidebar)
        views = ttk.Frame(self)
        views.grid(row=1, column=1, sticky="nsew")
        self._build_views(views)
        self._redraw()

    def _style(self, root):
        """Set a consistent dark palette for the window and ttk controls."""
        root.configure(background=WINDOW)
        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("TFrame", background=WINDOW)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("TLabel", background=WINDOW, foreground=TEXT)
        style.configure("Panel.TLabel", background=PANEL, foreground=TEXT)
        style.configure("Status.TLabel", background=PANEL, foreground=ACCENT)
        style.configure("Error.TLabel", background=PANEL, foreground=ERROR)
        style.configure("Title.TLabel", font=("TkDefaultFont", 23, "bold"))
        style.configure("Heading.TLabel", font=("TkDefaultFont", 13, "bold"))
        style.configure("Hint.TLabel", foreground=MUTED)
        style.configure("TButton", padding=(9, 6), background="#2a3a50", foreground=TEXT)
        style.map("TButton", background=[("active", "#385372")])
        style.configure("Run.TButton", background=ACCENT, foreground="#102922")
        style.map("Run.TButton", background=[("active", "#b2ffe5")])
        style.configure("TCheckbutton", background=PANEL, foreground=TEXT)
        style.map("TCheckbutton", background=[("active", PANEL)])
        style.configure("TEntry", padding=4, fieldbackground="#f2f6fa", foreground="#172232")
        style.configure("TCombobox", padding=4, foreground="#172232")
        style.map("TCombobox", fieldbackground=[("readonly", "#f2f6fa")])

    def show_help(self):
        """Open or raise the scrollable guide to experiment controls and results."""
        if self.help_window is not None and self.help_window.winfo_exists():
            self.help_window.lift()
            return
        window = tk.Toplevel(self.root)
        self.help_window = window
        window.title("Experiment help")
        window.transient(self.root)
        window.geometry("640x540")
        window.minsize(420, 280)
        frame = ttk.Frame(window, padding=16)
        frame.pack(fill="both", expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        guide = tk.Text(frame, wrap="word", background=PANEL, foreground=TEXT, padx=12, pady=12, font="TkDefaultFont")
        guide.insert("1.0", HELP_TEXT)
        guide.configure(state="disabled")
        guide.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=guide.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        guide.configure(yscrollcommand=scrollbar.set)
        ttk.Button(frame, text="Close", command=window.destroy).grid(row=1, column=0, sticky="e", pady=(8, 0))

    def _build_controls(self, panel):
        """Build settings, controls for detection, and the status display."""
        panel.columnconfigure(0, weight=1)
        row = 0
        ttk.Label(panel, text="Experiment settings", style="Panel.TLabel").grid(row=row, sticky="w")
        row += 1
        for key, label, _, _ in FIELDS:
            ttk.Label(panel, text=label, style="Panel.TLabel").grid(row=row, sticky="w", pady=(7, 2))
            entry = ttk.Entry(panel, width=24)
            entry.insert(0, str(getattr(self.model.settings, key)))
            entry.grid(row=row + 1, sticky="ew")
            entry.bind("<Return>", self.apply_settings)
            self.entries[key] = entry
            row += 2
        ttk.Label(panel, text="Slit configuration", style="Panel.TLabel").grid(row=row, sticky="w", pady=(7, 2))
        self.mode = ttk.Combobox(panel, values=[mode.value for mode in MODES], state="readonly", width=28)
        self.mode.current(0)
        self.mode.grid(row=row + 1, sticky="ew")
        ttk.Button(panel, text="Apply settings", command=self.apply_settings).grid(row=row + 2, sticky="ew", pady=(8, 3))
        self.status_label = ttk.Label(panel, textvariable=self.status, style="Status.TLabel", wraplength=236)
        self.status_label.grid(row=row + 3, sticky="w", pady=(1, 10))
        row += 4
        rate_label = ttk.Label(panel, text="Detections per second", style="Panel.TLabel")
        rate_label.grid(row=row, sticky="w", pady=(0, 2))
        self.rate = ttk.Combobox(panel, values=RATES, state="readonly", width=12)
        self.rate.current(1)
        self.rate.grid(row=row + 1, sticky="ew")
        self.run_button = ttk.Button(panel, text="Start", command=self.toggle_run, style="Run.TButton")
        self.run_button.grid(row=row + 2, sticky="ew", pady=(8, 4))
        actions = ttk.Frame(panel, style="Panel.TFrame")
        actions.grid(row=row + 3, sticky="ew")
        actions.columnconfigure((0, 1), weight=1)
        ttk.Button(actions, text="Add one", command=self._single_hit).grid(row=0, column=0, sticky="ew", padx=(0, 3))
        ttk.Button(actions, text="Clear", command=self.clear).grid(row=0, column=1, sticky="ew", padx=(3, 0))
        ttk.Checkbutton(panel, text="Show predicted fringes", variable=self.prediction, command=self._redraw).grid(
            row=row + 4, sticky="w", pady=(7, 0),
        )

    def _build_views(self, panel):
        """Lay out the 3D apparatus above the reference intensity plot."""
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(1, weight=2)
        panel.rowconfigure(4, weight=1)
        header = ttk.Frame(panel)
        header.grid(row=0, sticky="ew", pady=(0, 5))
        ttk.Label(header, text="Optical bench", style="Heading.TLabel").pack(side="left")
        ttk.Button(header, text="Reset view", command=self._reset_view).pack(side="right")
        self.bench = BenchView(panel)
        self.bench.grid(row=1, sticky="nsew")
        ttk.Label(panel, text="Drag to orbit in any direction.", style="Hint.TLabel").grid(row=2, sticky="w", pady=(5, 9))
        ttk.Label(panel, textvariable=self.count, style="Hint.TLabel").grid(row=2, sticky="e")
        plot_header = ttk.Frame(panel)
        plot_header.grid(row=3, sticky="ew", pady=(0, 5))
        self.plot_title = ttk.Label(plot_header, text="Relative intensity", style="Heading.TLabel")
        self.plot_title.pack(side="left")
        self.plot_button = ttk.Button(plot_header, text="Compare detections", command=self._toggle_comparison)
        self.plot_button.pack(side="right")
        self.profile = ProfileView(panel)
        self.profile.grid(row=4, sticky="nsew")

    def _reset_view(self):
        """Restore the initial camera orientation."""
        self.bench.reset_camera()

    def _toggle_comparison(self):
        """Switch the plot and label the newly displayed quantity."""
        self.profile.toggle_comparison()
        if self.profile.comparison:
            self.plot_title.configure(text="Detections per bin")
            self.plot_button.configure(text="Show relative intensity")
        else:
            self.plot_title.configure(text="Relative intensity")
            self.plot_button.configure(text="Compare detections")

    def _redraw(self):
        """Synchronize the two views with the current simulation."""
        self.bench.show(self.model, self.prediction.get())
        self.profile.show(self.model)
        self._update_count()

    def _update_count(self):
        """Display total detections, including hits older than the visible history."""
        total = self.model.total_hits
        noun = "detection" if total == 1 else "detections"
        suffix = f" · latest {MAX_VISIBLE_HITS:,} shown" if total > MAX_VISIBLE_HITS else ""
        self.count.set(f"{total:,} {noun}{suffix}")

    def apply_settings(self, event=None):
        """Validate pending entries; replace the model only for a valid new setup."""
        try:
            entries = {key: entry.get() for key, entry in self.entries.items()}
            settings = Settings.from_text(entries, MODES[self.mode.current()])
        except ValueError as error:
            self.status_label.configure(style="Error.TLabel")
            self.status.set(str(error))
            return
        self.status_label.configure(style="Status.TLabel")
        self.status.set("Settings applied.")
        if settings != self.model.settings:
            self.pause()
            self.model = Simulation(settings, self.model.rng)
            self._redraw()

    def _single_hit(self):
        """Add a single localized hit to the screen."""
        self.bench.add_hit(self.model.detect())
        self._update_count()
        self.profile.refresh_hits()

    def clear(self):
        """Clear the detector and update both the image and the count."""
        self.model.clear()
        self._redraw()

    def toggle_run(self):
        """Start the detection timer or pause an active run."""
        if self.timer is None:
            self.run_button.configure(text="Pause")
            self.timer = self.after(FRAME_MS, self._tick)
        else:
            self.pause()

    def pause(self):
        """Cancel any pending frame and leave the existing hits visible."""
        if self.timer is not None:
            self.after_cancel(self.timer)
            self.timer = None
        self.run_button.configure(text="Start")

    def _tick(self):
        """Generate one frame of detections and put the next frame on the Tk queue."""
        for _ in range(RATES[self.rate.current()] * FRAME_MS // 1000):
            self.bench.add_hit(self.model.detect())
        self._update_count()
        self.profile.refresh_hits()
        self.timer = self.after(FRAME_MS, self._tick)

    def close(self):
        """Stop the timer and close the window."""
        self.pause()
        self.root.destroy()
