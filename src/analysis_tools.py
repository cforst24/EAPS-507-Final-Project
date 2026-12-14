
import numpy as np


def calculate_wind_speed(u, v):
    '''
    Calculate wind speed from the U and V wind components.

    Parameters:
        u: East-west wind component (m/s).
        v: North-south wind component (m/s).

    Returns:
        Wind speed in meters per second.
    '''
    return np.sqrt(u**2 + v**2)


def geopotential_to_height(geopotential, gravity=9.80665):
    '''
    Convert geopotential to geopotential height.

    Parameters:
        geopotential: Geopotential in m^2/s^2.
        gravity: Gravitational acceleration in m/s^2.

    Returns:
        Geopotential height in meters.
    '''
    if gravity <= 0:
        raise ValueError('Gravity must be greater than zero.')

    return geopotential / gravity


def kelvin_to_celsius(temperature):
    '''
    Convert temperature from Kelvin to Celsius.

    Parameters:
        temperature: Temperature in Kelvin.

    Returns:
        Temperature in degrees Celsius.
    '''
    return temperature - 273.15


def calculate_area_weighted_mean(data, latitude):
    '''
    Calculate an area-weighted mean using latitude weights.

    Parameters:
        data: DataArray containing latitude and longitude dimensions.
        latitude: Latitude coordinate values in degrees.

    Returns:
        Area-weighted average of the data.
    '''
    weights = np.cos(np.deg2rad(latitude))

    return data.weighted(weights).mean(
        dim=('latitude', 'longitude')
    )
