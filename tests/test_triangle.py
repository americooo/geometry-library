import pytest
from geometry.triangle import Triangle

def test_triangle_area():
    triangle = Triangle(3, 4, 5)
    assert round(triangle.area(), 2) == 6.0

def test_right_triangle():
    triangle = Triangle(3, 4, 5)
    assert triangle.is_right_triangle() is True
