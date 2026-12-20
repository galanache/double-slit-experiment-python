"""Unit tests for optics, camera geometry and the simulation service."""

import unittest
from dataclasses import replace
from math import asin, pi, tan
from random import Random

from geometry import Camera
from optics import SlitMode, intensity, phasor, sinc, squared_magnitude
from simulation import BIN_COUNT, FIELDS, HISTOGRAM_BIN_SIZE, MAX_VISIBLE_HITS, Settings, Simulation


class OpticsTests(unittest.TestCase):
    def test_sinc_at_zero_and_first_zero(self):
        self.assertEqual(sinc(0), 1)
        self.assertAlmostEqual(sinc(pi), 0)

    def test_phasor_components_and_squared_magnitude(self):
        real, imaginary = phasor(2.0, pi / 2)
        self.assertAlmostEqual(real, 0)
        self.assertAlmostEqual(imaginary, 2)
        self.assertAlmostEqual(squared_magnitude((real, imaginary)), 4)
        self.assertEqual(squared_magnitude((3, -4)), 25)

    def test_center_normalization_and_symmetry(self):
        for mode, expected in zip(SlitMode, (1, 0.25, 0.5)):
            with self.subTest(mode=mode):
                parameters = (532e-9, 55e-6, 220e-6, 1.2, mode)
                self.assertEqual(intensity(0, *parameters), expected)
                self.assertEqual(intensity(-0.002, *parameters), intensity(0.002, *parameters))

    def test_dark_fringe_only_in_coherent_mode(self):
        wavelength, width, spacing, distance = 532e-9, 55e-6, 220e-6, 1.2
        first_minimum = distance * tan(asin(wavelength / (2 * spacing)))
        params = (first_minimum, wavelength, width, spacing, distance)
        self.assertAlmostEqual(intensity(*params, SlitMode.COHERENT), 0)
        self.assertGreater(intensity(*params, SlitMode.DISTINGUISHABLE), 0.45)

    def test_first_single_slit_minimum(self):
        wavelength, width = 532e-9, 55e-6
        position = 1.2 * tan(asin(wavelength / width))
        self.assertAlmostEqual(intensity(position, wavelength, width, 220e-6, 1.2, SlitMode.SINGLE), 0)


class SettingsTests(unittest.TestCase):
    def setUp(self):
        defaults = Settings()
        self.entries = {key: str(getattr(defaults, key)) for key, _, _, _ in FIELDS}

    def test_parse_valid_decimal_and_mode(self):
        self.entries["distance_m"] = " 2,5 "
        settings = Settings.from_text(self.entries, SlitMode.SINGLE)
        self.assertEqual(settings.distance_m, 2.5)
        self.assertIs(settings.mode, SlitMode.SINGLE)

    def test_reject_empty_and_text(self):
        for raw in ("", "word", "1,2.3"):
            with self.subTest(raw=raw):
                self.entries["wavelength_nm"] = raw
                with self.assertRaisesRegex(ValueError, "Enter a number"):
                    Settings.from_text(self.entries, SlitMode.COHERENT)

    def test_reject_out_of_range_or_nonfinite(self):
        for key, _, low, high in FIELDS:
            for value in (low - 0.1, high + 0.1, float("nan"), float("inf")):
                with self.subTest(key=key, value=value):
                    with self.assertRaisesRegex(ValueError, "must be between"):
                        replace(Settings(), **{key: value})

    def test_reject_missing_and_nontext_entries(self):
        del self.entries["wavelength_nm"]
        with self.assertRaisesRegex(ValueError, "Enter a number for wavelength"):
            Settings.from_text(self.entries, SlitMode.COHERENT)
        self.entries["wavelength_nm"] = None
        with self.assertRaisesRegex(ValueError, "Enter a number for wavelength"):
            Settings.from_text(self.entries, SlitMode.COHERENT)

    def test_reject_nonnumeric_values_in_direct_settings(self):
        for value in (True, None, "1.2"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "Screen distance"):
                    Settings(distance_m=value)

    def test_validate_slit_gap_and_mode(self):
        with self.assertRaisesRegex(ValueError, "smaller than slit spacing"):
            Settings(slit_width_um=55, slit_spacing_um=55)
        with self.assertRaisesRegex(ValueError, "slit configuration"):
            Settings(mode="unknown")


class SimulationTests(unittest.TestCase):
    def test_profile_shape_and_nonnegative_weights(self):
        model = Simulation(Settings())
        self.assertEqual(len(model.profile), BIN_COUNT)
        self.assertEqual(model.profile[BIN_COUNT // 2], 1)
        for left, right in zip(model.profile, reversed(model.profile)):
            self.assertGreaterEqual(left, 0)
            self.assertAlmostEqual(left, right, places=12)

    def test_sampling_matches_bright_and_dark_regions(self):
        model = Simulation(Settings(), Random(17))
        bright, dark = 0, 0
        dark_position = 1.2 * tan(asin(532e-9 / (2 * 220e-6))) / 0.014
        for _ in range(10_000):
            position, height = model.detect()
            self.assertTrue(-1 <= position <= 1 and -1 <= height <= 1)
            bright += abs(position) < 0.012
            dark += abs(position - dark_position) < 0.012
        self.assertGreater(bright, 12 * dark)
        self.assertEqual(model.total_hits, 10_000)
        self.assertEqual(len(model.hits), MAX_VISIBLE_HITS)
        self.assertEqual(sum(model.histogram), 10_000)
        self.assertAlmostEqual(sum(model.expected_counts()), 10_000)
        model.clear()
        self.assertEqual(model.total_hits, 0)
        self.assertFalse(model.hits)
        self.assertFalse(any(model.histogram))
        self.assertFalse(any(model.expected_counts()))

    def test_histogram_counts_the_same_intervals_used_for_prediction(self):
        model = Simulation(Settings(), Random(22))
        bin_count = BIN_COUNT // HISTOGRAM_BIN_SIZE
        observed = [0] * bin_count
        for _ in range(120):
            position, _ = model.detect()
            observed[int((position + 1) * bin_count / 2)] += 1
        self.assertEqual(observed, model.histogram)
        central_bin = bin_count // 2
        start = central_bin * HISTOGRAM_BIN_SIZE
        expected = 120 * sum(model.profile[start : start + HISTOGRAM_BIN_SIZE]) / sum(model.profile)
        self.assertAlmostEqual(model.expected_counts()[central_bin], expected)


class CameraTests(unittest.TestCase):
    def test_projection_uses_yaw_and_elevation(self):
        self.assertEqual(Camera(0, 0).project((2, 4, 6)), (2, 6))
        horizontal, vertical = Camera(90, 90).project((2, 4, 6))
        self.assertAlmostEqual(horizontal, -4)
        self.assertAlmostEqual(vertical, -2)

    def test_drag_wraps_full_turn_in_both_directions(self):
        self.assertEqual(Camera().rotate(720, 0), Camera())
        self.assertEqual(Camera(358, 0).rotate(8, 0), Camera(2, 0))
        self.assertEqual(Camera(2, 0).rotate(-8, 0), Camera(358, 0))

    def test_drag_reaches_both_poles(self):
        self.assertEqual(Camera(0, 0).rotate(0, 1000), Camera(0, 90))
        self.assertEqual(Camera(0, 0).rotate(0, -1000), Camera(0, -90))
        self.assertAlmostEqual(Camera(45, 90).to_view((0, 0, 1))[2], 1)
        self.assertAlmostEqual(Camera(45, -90).to_view((0, 0, 1))[2], -1)
