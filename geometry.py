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
        """Orbit through a full turn and between the two vertical poles."""
        yaw = (self.yaw + dx * 0.5) % 360
        pitch = max(-90, min(90, self.pitch + dy * 0.5))
        return Camera(yaw, pitch)

    def project(self, point: Point3D) -> tuple[float, float]:
        """Rotate a 3D point and return its horizontal and vertical coordinates."""
        horizontal, vertical, _ = self.to_view(point)
        return horizontal, vertical

    def to_view(self, point: Point3D) -> Point3D:
        """Return the rotated horizontal, vertical and toward-camera coordinates."""
        x, y, z = point
        yaw = radians(self.yaw)
        pitch = radians(self.pitch)
        horizontal = x * cos(yaw) - y * sin(yaw)
        forward = x * sin(yaw) + y * cos(yaw)
        vertical = z * cos(pitch) - forward * sin(pitch)
        depth = forward * cos(pitch) + z * sin(pitch)
        return horizontal, vertical, depth
