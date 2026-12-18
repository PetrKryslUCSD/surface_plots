# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from surface_plots import setup, show, plot_parametric_surface, plot_parametric_wireframe
from various_surfaces import sphere

X, Y, Z = sphere(radius=2.0)
    
fig = setup()
# This is a half sphere.
plot_parametric_wireframe(fig, X, Y, Z, 
                            u_range=(0, 2*np.pi), v_range=(0, np.pi/2),
                            u_resolution=6, v_resolution=5)
show(fig)

fig = setup()
# This is a spherical cap, not a full sphere. The internal angle v is limited to pi/4.
plot_parametric_surface(fig, X, Y, Z, 
                            u_range=(0, 2*np.pi), v_range=(np.pi/4, np.pi/2),
                            u_resolution=32, v_resolution=15)

show(fig)