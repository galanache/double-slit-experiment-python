"""Validate experiment settings and sample detections from the intensity profile."""

from bisect import bisect_right
from collections import deque
from dataclasses import dataclass
from itertools import accumulate
from random import Random

from optics import SlitMode, intensity

HISTOGRAM_BIN_SIZE = 9
BIN_COUNT = 89 * HISTOGRAM_BIN_SIZE
MAX_VISIBLE_HITS = 1800

# Key, label, inclusive minimum, inclusive maximum.
FIELDS = (
    ("wavelength_nm", "Wavelength (nm)", 380, 750),
    ("slit_width_um", "Slit width (µm)", 10, 140),
    ("slit_spacing_um", "Slit spacing (µm)", 50, 400),
    ("distance_m", "Screen distance (m)", 0.5, 5),
    ("half_span_mm", "Screen half-width (mm)", 5, 30),
)


@dataclass(frozen=True)
class Settings:
    """Physical parameters in their display units."""

    wavelength_nm: float = 532
    slit_width_um: float = 55
    slit_spacing_um: float = 220
    distance_m: float = 1.2
    half_span_mm: float = 14
    mode: SlitMode = SlitMode.COHERENT

    def __post_init__(self):
        """Check individual ranges and require two non-overlapping slits."""
        for key, label, low, high in FIELDS:
            value = getattr(self, key)
            if type(value) not in (int, float) or not low <= value <= high:
                raise ValueError(f"{label} must be between {low:g} and {high:g}.")
        if self.slit_width_um >= self.slit_spacing_um:
            raise ValueError("Slit width must be smaller than slit spacing.")
        if not isinstance(self.mode, SlitMode):
            raise ValueError("Select a slit configuration.")

    @classmethod
    def from_text(cls, entries: dict[str, str], mode: SlitMode) -> "Settings":
        """Parse all named fields and reject missing, malformed or invalid values.

        Accept a decimal point or comma. Raise ValueError with the field label
        when an entry cannot be used to construct valid settings.
        """
        numbers = {}
        for key, label, _, _ in FIELDS:
            try:
                numbers[key] = float(entries[key].strip().replace(",", "."))
            except (AttributeError, KeyError, ValueError):
                raise ValueError(f"Enter a number for {label.lower()}.") from None
        return cls(**numbers, mode=mode)


class Simulation:
    """Maintain the theoretical profile, detection counts and recent hits."""

    def __init__(self, settings: Settings, rng: Random | None = None):
        """Build intensity weights for validated settings and an optional RNG.

        Supply a seeded Random instance to reproduce a sequence of detections.
        Positions used by the optical equations are converted to SI units.
        """
        self.settings = settings
        self.rng = rng if rng is not None else Random()
        self.hits: deque[tuple[float, float]] = deque(maxlen=MAX_VISIBLE_HITS)
        self.profile = tuple(
            intensity(
                ((index + 0.5) * 2 / BIN_COUNT - 1) * settings.half_span_mm * 1e-3,
                settings.wavelength_nm * 1e-9,
                settings.slit_width_um * 1e-6,
                settings.slit_spacing_um * 1e-6,
                settings.distance_m,
                settings.mode,
            )
            for index in range(BIN_COUNT)
        )
        self.cumulative = tuple(accumulate(self.profile))
        total_intensity = self.cumulative[-1]
        self.bin_probabilities = tuple(
            sum(self.profile[start : start + HISTOGRAM_BIN_SIZE]) / total_intensity
            for start in range(0, BIN_COUNT, HISTOGRAM_BIN_SIZE)
        )
        self.clear()

    def expected_counts(self) -> tuple[float, ...]:
        """Return the expected count per histogram bin for the observed sample size."""
        return tuple(self.total_hits * probability for probability in self.bin_probabilities)

    def detect(self) -> tuple[float, float]:
        """Record one hit with both screen coordinates in the interval [-1, 1]."""
        target = self.rng.random() * self.cumulative[-1]
        index = bisect_right(self.cumulative, target, hi=BIN_COUNT - 1)
        transverse = (index + self.rng.random()) * 2 / BIN_COUNT - 1
        height = 2 * self.rng.random() - 1
        hit = (transverse, height)
        self.hits.append(hit)
        self.histogram[index // HISTOGRAM_BIN_SIZE] += 1
        self.total_hits += 1
        return hit

    def clear(self):
        """Reset the detector, the histogram and the total count."""
        self.hits.clear()
        self.histogram = [0] * len(self.bin_probabilities)
        self.total_hits = 0
