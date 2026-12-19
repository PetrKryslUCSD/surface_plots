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
    return np.array([(xi - 1) * (eta - 1) / 4,
                  (xi + 1) * (eta - 1) / -4,
                  (xi + 1) * (eta + 1) / 4,
                  (xi - 1) * (eta + 1) / -4]).reshape(4, 1)

def q4fe(xyz):
    def interp(u, v, d):
        d.reshape(4, 1)
        res = u.copy()
        for j in range(u.shape[0]):
            for i in range(u.shape[1]):
                res[j, i] = np.dot(d, _N4(u[j, i], v[j, i]))[0]
        return res
    def X(u, v): return interp(u, v, xyz[:, 0])
    def Y(u, v): return interp(u, v, xyz[:, 1])
    def Z(u, v): return interp(u, v, xyz[:, 2])
    return {'X': X, 'Y': Y, 'Z': Z}


        
