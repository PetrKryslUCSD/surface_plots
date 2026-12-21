# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:38:24 2026

@author: Petr Krysl
"""

import numpy as np

def tangent_vector(gfuncs, u, v, direction="u"):
    """
    Compute the tangent vector of the parametric surface at (u, v) in the specified direction.
    
    Parameters
    ----------
        gfuncs: dictionary with keys 'X', 'Y', 'Z' mapping to functions (u, v) -> x,y,z
        u, v: parametric coordinates
        direction: "u" or "v"
        
    Returns
    -------
        tangent vector as a numpy array [dx, dy, dz]
    """
    if direction not in ["u", "v"]:
        raise ValueError("direction must be 'u' or 'v'")
    if not 'dXdu' in gfuncs:
        # Numerical differentiation will be used below
        eps = 1e-8
        if direction == "u":
            du = eps
            dv = 0
        elif direction == "v":
            du = 0
            dv = eps
        t_X = (gfuncs['X'](u + du, v + dv) - gfuncs['X'](u, v)) / eps
        t_Y = (gfuncs['Y'](u + du, v + dv) - gfuncs['Y'](u, v)) / eps
        t_Z = (gfuncs['Z'](u + du, v + dv) - gfuncs['Z'](u, v)) / eps
    else:
        if direction == "u":
            t_X = gfuncs['dXdu'](u, v)
            t_Y = gfuncs['dYdu'](u, v)
            t_Z = gfuncs['dZdu'](u, v)
        elif direction == "v":
            t_X = gfuncs['dXdv'](u, v)
            t_Y = gfuncs['dYdv'](u, v)
            t_Z = gfuncs['dZdv'](u, v)
    if t_X.shape != ():
        t_X, t_Y, t_Z = t_X[0], t_Y[0], t_Z[0]
    return np.array([t_X, t_Y, t_Z])

def location(gfuncs, u, v):
    """
    Compute the location on the parametric surface at (u, v).
    
    Parameters
    ----------
        gfuncs: dictionary with keys 'X', 'Y', 'Z' mapping to functions (u, v) -> x,y,z
        u, v: parametric coordinates
        
    Returns
    -------
        location as a numpy array [x, y, z]
    """
    x = gfuncs['X'](u, v)
    y = gfuncs['Y'](u, v)
    z = gfuncs['Z'](u, v)
    return np.array([x[0], y[0], z[0]])

def metric_tensor(gfuncs, u, v):
    """
    Compute the metric tensor of the parametric surface at (u, v).
    
    Parameters
    ----------
        gfuncs: dictionary with keys 'X', 'Y', 'Z' mapping to functions (u, v) -> x,y,z
        u, v: parametric coordinates
        
    Returns
    -------
        metric tensor as a 2x2 numpy array
    """
    tu = tangent_vector(gfuncs, u, v, direction="u")
    tv = tangent_vector(gfuncs, u, v, direction="v")
    E = np.dot(tu, tu)
    F = np.dot(tu, tv)
    G = np.dot(tv, tv)
    return np.array([[E, F], [F, G]])