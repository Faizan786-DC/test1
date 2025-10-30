"""Tests for cylinder.py using pytest
TPRG2131 Fall 2025 Test 1
Name: Faizan Patel
Student ID: 100998579
"""

from cylinder import volume_cylinder, area_cylinder
from pytest import approx, raises


# ---------------------------------------------------------
# Part A: Test the normal (positive) cases for both functions
# ---------------------------------------------------------

def test_volume_cylinder():
    """Test that the volume function gives correct results."""
    # diameter = 1, height = 2 → expected volume = 1.5708
    assert volume_cylinder(1, 2) == approx(1.5708, rel=1e-4)
    # diameter = 0.1, height = 4 → expected volume = 0.031416
    assert volume_cylinder(0.1, 4) == approx(0.031416, rel=1e-4)
    # diameter = 2, height = 1 → expected volume = 3.1416
    assert volume_cylinder(2, 1) == approx(3.1416, rel=1e-4)


def test_area_cylinder():
    """Test that the area function gives correct results."""
    assert area_cylinder(1, 2) == approx(7.8540, rel=1e-4)
    assert area_cylinder(0.1, 4) == approx(1.2723, rel=1e-4)
    assert area_cylinder(2, 1) == approx(12.5664, rel=1e-4)


# ---------------------------------------------------------
# Part D: Test that both functions raise ValueError
#         when the height is negative
# ---------------------------------------------------------

def test_volume_cylinder_negative_height():
    """Check that ValueError is raised for a negative height."""
    with raises(ValueError):
        volume_cylinder(1, -5)


def test_area_cylinder_negative_height():
    """Check that ValueError is raised for a negative height."""
    with raises(ValueError):
        area_cylinder(1, -3)
