"""Far-field light intensity for one or two identical rectangular slits."""

from enum import Enum
from math import cos, hypot, pi, sin


class SlitMode(Enum):
    """Ways to combine the contributions of the two slits."""

    COHERENT = "Two slits · interference"
    SINGLE = "One slit · diffraction"
    DISTINGUISHABLE = "Two slits · distinguishable paths"


def sinc(value: float) -> float:
    """Return sin(value)/value, including its limit at zero."""
    return sin(value) / value if value != 0.0 else 1.0


def intensity(
    position: float, # the distance between the generator and the screen
    wavelength: float,
    slit_width: float,
    slit_spacing: float,
    distance: float, # the distance between the slits and the screen
    mode: SlitMode,
) -> float:
    """Return relative screen intensity. All lengths are in meters."""
    sin_theta = position / hypot(distance, position)
    diffraction = sinc(pi * slit_width * sin_theta / wavelength) ** 2
    if mode is SlitMode.SINGLE:
        return diffraction / 4
    if mode is SlitMode.DISTINGUISHABLE:
        return diffraction / 2
    half_phase_difference = pi * slit_spacing * sin_theta / wavelength
    return diffraction * cos(half_phase_difference) ** 2
