# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from surface_plots import setup, show, set_title, plot_parametric_surface, plot_parametric_wireframe
from various_surfaces import sphere, monge_sphere

X, Y, Z = sphere(radius=2.0)
    
fig = setup()
# This is a half sphere.
plot_parametric_wireframe(fig, X, Y, Z, 
                            u_range=(0, 2*np.pi), v_range=(0, np.pi/2),
                            u_resolution=20, v_resolution=5, include="u", color="r")
plot_parametric_wireframe(fig, X, Y, Z, 
                            u_range=(0, 2*np.pi), v_range=(0, np.pi/2),
                            u_resolution=20, v_resolution=5, include="v", color="b")
set_title(fig, "Half sphere, parametric coordinate curves")
show(fig)

# fig = setup()
# # This is a spherical cap, not a full sphere. The internal angle v is limited to pi/4.
# plot_parametric_surface(fig, X, Y, Z, 
#                             u_range=(0, 2*np.pi), v_range=(np.pi/4, np.pi/2),
#                             u_resolution=32, v_resolution=15)

# show(fig)

radius = 12.0
X, Y, Z = monge_sphere(radius=radius)

fig = setup()
# This is a spherical cap on the base of a square.
plot_parametric_wireframe(fig, X, Y, Z, 
                            u_range=(-radius/2, radius/2), v_range=(-radius/2, radius/2),
                            u_resolution=10, v_resolution=10, include="u", color="r")
plot_parametric_wireframe(fig, X, Y, Z, 
                            u_range=(-radius/2, radius/2), v_range=(-radius/2, radius/2),
                            u_resolution=10, v_resolution=10, include="v", color="b")
set_title(fig, "Monge spherical cap, parametric coordinate curves")
show(fig)
