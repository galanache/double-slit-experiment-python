"""Integration tests for the real Tk widgets and entry point."""

import importlib
import runpy
import tkinter as tk
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from app import ExperimentApp
from geometry import Camera
from optics import SlitMode
from scene import BenchView
from simulation import MAX_VISIBLE_HITS


class EntryPointTests(unittest.TestCase):
    def test_script_constructs_app_and_enters_event_loop(self):
        with patch("tkinter.Tk") as root, patch("app.ExperimentApp") as app:
            importlib.import_module("main")
            root.assert_not_called()
            runpy.run_module("main", run_name="__main__")
        app.assert_called_once_with(root.return_value)
        root.return_value.mainloop.assert_called_once_with()


class AppTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.app = ExperimentApp(self.root)
        self.addCleanup(self.app.close)
        self.root.update()

    def _enter(self, field, value):
        entry = self.app.entries[field]
        entry.delete(0, "end")
        entry.insert(0, value)

    def test_settings_validate_and_apply_without_mutating_previous_model(self):
        previous = self.app.model
        self.app._single_hit()
        self._enter("wavelength_nm", "oops")
        self.app.apply_settings()
        self.assertIs(self.app.model, previous)
        self.assertIn("Enter a number", self.app.status.get())
        self.assertEqual(self.app.model.total_hits, 1)
        self._enter("wavelength_nm", "532")
        self.app.apply_settings()
        self.assertIs(self.app.model, previous)
        self.app.mode.current(1)
        self._enter("distance_m", "2,5")
        self.app.apply_settings()
        self.assertEqual(self.app.status.get(), "Settings applied.")
        self.assertEqual(self.app.model.settings.distance_m, 2.5)
        self.assertIs(self.app.model.settings.mode, SlitMode.SINGLE)
        self.assertEqual(self.app.model.total_hits, 0)
        self.assertIs(self.app.bench.model, self.app.profile.model)

    def test_timer_adds_hits_and_pause_keeps_them(self):
        self.app.rate.current(0)
        self.app.run_button.invoke()
        finished = tk.BooleanVar(self.root)
        trace = self.app.count.trace_add("write", lambda *_: finished.set(True))
        timeout = self.root.after(500, lambda: finished.set(True))
        self.root.wait_variable(finished)
        self.root.after_cancel(timeout)
        self.app.count.trace_remove("write", trace)
        self.app.run_button.invoke()
        self.assertIsNone(self.app.timer)
        self.assertEqual(self.app.count.get(), "1 detection")
        self.app.clear()
        self.assertEqual(self.app.model.total_hits, 0)
        self.assertFalse(self.app.bench.hit_ids)

    def test_orbit_prediction_overlay_and_retention(self):
        app = self.app
        bench = app.bench
        self.assertGreater(len(app.profile.find_all()), 10)
        initial_scene_items = len(bench.find_all())
        app.prediction.set(True)
        app._redraw()
        self.assertGreater(len(bench.find_all()), initial_scene_items + 100)
        bench._begin_drag(SimpleNamespace(x=36, y=12))
        bench._drag(SimpleNamespace(x=60, y=36))
        self.assertNotEqual(bench.camera, Camera())
        app._reset_view()
        self.assertEqual(bench.camera, Camera())
        for _ in range(MAX_VISIBLE_HITS + 1):
            app._single_hit()
        self.assertEqual(len(bench.hit_ids), MAX_VISIBLE_HITS)
        self.assertIn("latest", app.count.get())
        app._redraw()
        self.assertEqual(len(bench.hit_ids), MAX_VISIBLE_HITS)

    def test_empty_bench_can_repaint_before_a_model_is_attached(self):
        bench = BenchView(self.root)
        bench.repaint()
        self.assertFalse(bench.find_all())
