# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: pkonl
"""

import numpy as np
import math

def sphere(radius=1.0):
    """
    Define sphere.

    The Abaqus convention of the spherical coordinate system is used.
    u is the azimuthal angle in the xy-plane from the x-axis. 
    v is the polar angle from the xy-plane. 
    """
    def X(u, v): return radius * np.cos(u) * np.cos(v)
    def Y(u, v): return radius * np.sin(u) * np.cos(v)
    def Z(u, v): return radius * np.sin(v)
    return {'X': X, 'Y': Y, 'Z': Z}

def cylinder(radius=1.0, height=2.0):
    """
    Define cylinder.

    The Abaqus convention of the cylindrical coordinate system is used.
    u is the azimuthal angle in the xy-plane from the x-axis.
    v is the axial coordinate.
    """
    def X(u, v): return radius * np.cos(u)
    def Y(u, v): return radius * np.sin(u)
    def Z(u, v): return v
    return {'X': X, 'Y': Y, 'Z': Z}

def torus(R=2, r=1):
    """
    Define torus.
    """
    def X(u, v): return (R + r * np.cos(v)) * np.cos(u)
    def Y(u, v): return (R + r * np.cos(v)) * np.sin(u)
    def Z(u, v): return r * np.sin(v)
    return {'X': X, 'Y': Y, 'Z': Z}

def monge_sphere(radius=1.0):
    """
    Define sphere in Monge form.
    """
    def X(u, v): return u
    def Y(u, v): return v
    def Z(u, v): return np.sqrt(radius**2 - u**2 - v**2)
    return {'X': X, 'Y': Y, 'Z': Z}

def _N4(xi, eta):
    N = np.array([(xi - 1) * (eta - 1) / 4,
                  (xi + 1) * (eta - 1) / -4,
                  (xi + 1) * (eta + 1) / 4,
                  (xi - 1) * (eta + 1) / -4]).reshape(4, 1)
    return N

def q4fe(xyz):
    def interp(u, v, d):
        d.reshape(4, 1)
        res = np.zeros_like(u)
        for j, _v in np.ndenumerate(u):
            res[j] = np.dot(d, _N4(u[j], v[j]))[0]
        return res
    def X(u, v): return interp(u, v, xyz[:, 0])
    def Y(u, v): return interp(u, v, xyz[:, 1])
    def Z(u, v): return interp(u, v, xyz[:, 2])
    return {'X': X, 'Y': Y, 'Z': Z}

      
def _N9(xi, eta):
    """
    9-node quadrilateral Lagrange shape functions.

    Node order:
      1 (-1,-1), 2 ( 1,-1), 3 ( 1, 1), 4 (-1, 1),
      5 ( 0,-1), 6 ( 1, 0), 7 ( 0, 1), 8 (-1, 0),
      9 ( 0, 0)

    Returns
    -------
    N : ndarray, shape (9,)
        Shape-function values.
    dN : ndarray, shape (9, 2)
        Derivatives [dN/dxi, dN/deta] for each node.
    """
    # 1D quadratic Lagrange functions at -1, 0, 1
    Lx = np.array([
        0.5 * xi * (xi - 1.0),
        1.0 - xi**2,
        0.5 * xi * (xi + 1.0)
    ])
    dLx = np.array([
        xi - 0.5,
        -2.0 * xi,
        xi + 0.5
    ])

    Ly = np.array([
        0.5 * eta * (eta - 1.0),
        1.0 - eta**2,
        0.5 * eta * (eta + 1.0)
    ])
    dLy = np.array([
        eta - 0.5,
        -2.0 * eta,
        eta + 0.5
    ])

    # Tensor-product indices for the stated node ordering
    indices = [
        (0, 0), (2, 0), (2, 2), (0, 2),
        (1, 0), (2, 1), (1, 2), (0, 1),
        (1, 1)
    ]

    N = np.empty(9)
    dN = np.empty((9, 2))

    for a, (i, j) in enumerate(indices):
        N[a] = Lx[i] * Ly[j]
        dN[a, 0] = dLx[i] * Ly[j]  # dN/dxi
        dN[a, 1] = Lx[i] * dLy[j]  # dN/deta

    return N.reshape(9, 1)

    
def q9fe(xyz):
    def interp(u, v, d):
        d.reshape(9, 1)
        res = np.zeros_like(u)
        for j, _v in np.ndenumerate(u):
            res[j] = np.dot(d, _N9(u[j], v[j]))[0]
        return res
    def X(u, v): return interp(u, v, xyz[:, 0])
    def Y(u, v): return interp(u, v, xyz[:, 1])
    def Z(u, v): return interp(u, v, xyz[:, 2])
    return {'X': X, 'Y': Y, 'Z': Z}
