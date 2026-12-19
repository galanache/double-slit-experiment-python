"""Orthographic camera for the three-dimensional optical bench."""

from dataclasses import dataclass
from math import cos, radians, sin

Point3D = tuple[float, float, float]
DEFAULT_YAW = 38.0
DEFAULT_PITCH = 22.0


@dataclass(frozen=True)
class Camera:
    """Project world coordinates using a yaw and an elevation in degrees."""

    yaw: float = DEFAULT_YAW
    pitch: float = DEFAULT_PITCH

    def rotate(self, dx: float, dy: float) -> "Camera":
        """Return a rotated camera within the usable viewing angles."""
        yaw = max(15, min(70, self.yaw + dx * 0.35))
        pitch = max(-8, min(48, self.pitch + dy * 0.35))
        return Camera(yaw, pitch)

    def project(self, point: Point3D) -> tuple[float, float]:
        """Rotate a 3D point and return its horizontal and vertical coordinates."""
        x, y, z = point
        yaw = radians(self.yaw)
        pitch = radians(self.pitch)
        horizontal = x * cos(yaw) - y * sin(yaw)
        depth = x * sin(yaw) + y * cos(yaw)
        vertical = z * cos(pitch) - depth * sin(pitch)
        return horizontal, vertical
