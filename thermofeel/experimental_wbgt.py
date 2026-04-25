# (C) Copyright 1996- ECMWF.
#
# This software is licensed under the terms of the Apache Licence Version 2.0
# which can be obtained at http://www.apache.org/licenses/LICENSE-2.0.
# In applying this licence, ECMWF does not waive the privileges and immunities
# granted to it by virtue of its status as an intergovernmental organisation
# nor does it submit to any jurisdiction.

import numpy as np

import thermofeel as thermofeel

# Lijigren WBGT
global Pr, rair, diamglobe, emisglobe, diamwick, emiswick, ratio, cp

mair = 28.97  # molecular weight of dry air (grams per mole)
mh2o = 18.015  # molecular weight of water vapor (grams per mole)
rgas = 8314.34  # ideal gas constant (J/kg mol Â· K)
cp = 1003.5  # Specific heat capacity of air at constant pressure (JÂ·kg-1Â·K-1)
stefanb = 0.000000056696  # stefan-boltzmann constant
ratio = cp * mair * (mh2o ** (-1))
rair = rgas * (mair ** (-1))
Pr = cp * ((cp + 1.25 * rair) ** (-1))  # Prandtl number

# globe constants
diamglobe = 0.0508  # diameter of globe (m)
emisglobe = 0.95  # emissivity of globe
albglobe = 0.05  # albedo of globe

# wick constants
emiswick = 0.95  # emissivity of the wick
albwick = 0.4  # albedo of the wick
diamwick = 0.007  # diameter of the wick
lenwick = 0.0254  # length of the wick

# surface constant
albsfc = 0.45


def viscosity(t2m):
    """
    Calculate viscosity
    :param t2m: (float array) 2m temperature [K]
    returns  air viscosity [kg/(m/s)]
    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770

    """
    pass


def thermcond(t2m, cp, rair):
    """
    Calculate thermal conductivity
    :param t2m: (float array) 2m temperature [K]
    :param cp: (int) Specific heat capacity of air at constant pressure [J^kg-1^K-1]
    :param rair: (int) physical constant
    returns  thermal conductivity
    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770

    """
    pass


def emisatm(t2m, rh, ps):
    """

    :param t2m: (float array) 2m temperature [K]
    :param rh:
    :param ps: (float array) Surface Pressure [Pa]
    returns atmospheric emissivity

    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770
    """
    pass


def diffusivity(t2m, ps):
    """

    :param t2m: (float array) 2m temperature [K]
    :param ps: (float array) Surface Pressure [Pa]
    returns diffusivity of water vapour in air [m2/s]
    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770
    """
    pass


def h_evap(t2m):
    """

    :param t2m:  (float array) 2m temperature [K]
    returns heat of evaporation (J/(kg K))
    """
    pass


def h_sphere_and_cylinder_in_air(t2m, ps, va, diamglobe, diamwick, Pr, cp, rair):
    """

    :param t2m: (float array) 2m temperature [K]
    :param ps: (float array) Surface Pressure [Pa]
    :param va: (float array) 10 wind speed [m/s]
    :param diamglobe: constant
    :param diamwick: constant
    :param Pr: constant
    :param cp: constant
    :param rair: constant

    returns convective heat tranfer coefficient for flow around a sphere [W/m2 K]
    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770
    """
    pass


def bgt_lijigren(
    t2m, rh, ps, ssrd, fdir, cossza, eatm, diamglobe, diamwick, Pr, va, cp, rair
):
    """

    :param t2m: (float array) 2m temperature [K]
    :param rh: Humidity Ratio by Vapor Partial Pressure
    :param ps: (float array) Surface Pressure [Pa]
    :param ssrd: is surface solar radiation downwards [J/m^-2]
    :param fdir: is total sky radiation [J/m^-2]
    :param cossza: is cosine of the solar zenith angle []
    :param eatm: constant
    :param diamglobe: constant
    :param diamwick: constant
    :param Pr: constant
    :param va: 10 meter wind speed [m/s]
    :param cp: constant
    :param rair: constant

    returns globe temperature from lijigren
    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770
    """
    pass


def wbt_lijigren(
    t2m, td, rh, ps, va, ssrd, fdir, cossza, rair, ratio, diamglobe, diamwick, Pr, cp
):
    """

    :param t2m: (float array) 2m temperature [K]
    :param td: (float array) 2m dew point temperature [K]
    :param rh: Humidity Ratio by Vapor Partial Pressure
    :param ps: (float array) Surface Pressure [Pa]
    :param va: 10 meter wind speed [m/s]
    :param ssrd: is surface solar radiation downwards [J/m^-2]
    :param fdir: is total sky radiation [J/m^-2]
    :param cossza: is cosine of the solar zenith angle
    :param rair: constant
    :param ratio: constant
    :param diamglobe: constant
    :param diamwick: constant
    :param Pr: constant
    :param cp: constant

    returns wet bulb temperature lijigren

    https://www.tandfonline.com/doi/abs/10.1080/15459620802310770
    """
    pass
