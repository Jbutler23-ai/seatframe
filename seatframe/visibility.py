"""A scalar reference for a finite sightline and one opaque triangle."""

from fractions import Fraction

from .geometry import SeatframeError


MAX_COORDINATE = 1_000_000


def _point(value):
    if not isinstance(value, (tuple, list)) or len(value) != 3:
        raise SeatframeError("A point needs three coordinates")
    if any(type(component) not in (int, float)
           or not -MAX_COORDINATE <= component <= MAX_COORDINATE for component in value):
        raise SeatframeError("Coordinates must be finite numbers within one million meters")
    return tuple(Fraction(component) for component in value)


def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def segment_triangle_hit(start, end, triangle):
    """Return the hit fraction along an open segment, or None for a miss.

    Triangle edges and vertices count as hits. Segment endpoints do not.
    Fractions preserve the supplied binary float values exactly; they do not
    recover intended decimal values. Coplanar segments and degenerate geometry
    are rejected rather than classified as clear. This is not an accelerated
    visibility query or a renderer.
    """
    start, end = _point(start), _point(end)
    if not isinstance(triangle, (tuple, list)) or len(triangle) != 3:
        raise SeatframeError("A triangle needs three points")
    a, b, c = map(_point, triangle)
    direction = _subtract(end, start)
    normal = _cross(_subtract(b, a), _subtract(c, a))
    if not any(direction) or not any(normal):
        raise SeatframeError("Zero length segments and degenerate triangles are unsupported")
    denominator = _dot(normal, direction)
    numerator = _dot(normal, _subtract(a, start))
    if denominator == 0:
        if numerator == 0:
            raise SeatframeError("Coplanar sightlines need a separate overlap calculation")
        return None
    fraction = numerator / denominator
    if not 0 < fraction < 1:
        return None
    point = tuple(origin + fraction * step for origin, step in zip(start, direction))
    for first, second in ((a, b), (b, c), (c, a)):
        side = _cross(_subtract(second, first), _subtract(point, first))
        if _dot(side, normal) < 0:
            return None
    return fraction
