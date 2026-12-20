"""Far-field light intensity for one or two identical rectangular slits."""

from enum import Enum
from math import cos, hypot, pi, sin

WaveAmplitude = tuple[float, float]


class SlitMode(Enum):
    """Ways to combine the contributions of the two slits."""

    COHERENT = "Two slits · interference"
    SINGLE = "One slit · diffraction"
    DISTINGUISHABLE = "Two slits · distinguishable paths"


def sinc(value: float) -> float:
    """Return sin(value)/value, including its limit at zero."""
    return sin(value) / value if value != 0.0 else 1.0


def phasor(amplitude: float, phase: float) -> WaveAmplitude:
    """Resolve a signed amplitude and phase in radians into real and imaginary parts."""
    return amplitude * cos(phase), amplitude * sin(phase)


def squared_magnitude(wave: WaveAmplitude) -> float:
    """Return the intensity associated with a complex wave amplitude."""
    real, imaginary = wave
    return real * real + imaginary * imaginary


def intensity(
    position: float,
    wavelength: float,
    slit_width: float,
    slit_spacing: float,
    distance: float,
    mode: SlitMode,
) -> float:
    """Calculate relative intensity at a transverse position measured from screen center.

    All lengths are in meters. Distance is the positive separation from the slit
    plate to the screen. Wavelength and aperture dimensions are positive. The
    central intensity with both identical slits coherent is normalized to one.
    """
    sin_theta = position / hypot(distance, position)
    amplitude = sinc(pi * slit_width * sin_theta / wavelength) / 2
    half_phase_difference = pi * slit_spacing * sin_theta / wavelength
    first = phasor(amplitude, -half_phase_difference)
    if mode is SlitMode.SINGLE:
        return squared_magnitude(first)
    second = phasor(amplitude, half_phase_difference)
    if mode is SlitMode.DISTINGUISHABLE:
        return squared_magnitude(first) + squared_magnitude(second)
    return squared_magnitude((first[0] + second[0], first[1] + second[1]))
