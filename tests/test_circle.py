import pytest
from geometry.circle import Circle

def test_circle_area():
    circle = Circle(10)
    assert round(circle.area(), 2) == 314.16
