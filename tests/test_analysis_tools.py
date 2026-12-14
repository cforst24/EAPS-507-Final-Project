
import numpy as np
import pytest
import xarray as xr

from src.analysis_tools import (
    calculate_wind_speed,
    geopotential_to_height,
    kelvin_to_celsius,
    calculate_area_weighted_mean
)


# Test 1
def test_calculate_wind_speed():
    result = calculate_wind_speed(3, 4)
    assert result == 5


# Test 2
def test_geopotential_to_height_invalid_gravity():
    with pytest.raises(ValueError):
        geopotential_to_height(100000, gravity=0)


# Test 3
def test_calculate_wind_speed_vectorized():
    u = np.array([3, 0, 5])
    v = np.array([4, 5, 12])

    result = calculate_wind_speed(u, v)
    expected = np.array([5, 5, 13])

    np.testing.assert_allclose(result, expected)


# Test 4
def test_geopotential_to_height():
    result = geopotential_to_height(98100)
    expected = 98100 / 9.80665

    assert np.isclose(result, expected)


# Test 5
def test_kelvin_to_celsius():
    result = kelvin_to_celsius(273.15)
    assert np.isclose(result, 0)


# Test 6
def test_calculate_area_weighted_mean():
    data = xr.DataArray(
        [[10, 10], [20, 20]],
        coords={
            'latitude': [0, 60],
            'longitude': [-100, -90]
        },
        dims=['latitude', 'longitude']
    )

    result = calculate_area_weighted_mean(data, data.latitude)
    assert np.isclose(result, 13.3333333)
