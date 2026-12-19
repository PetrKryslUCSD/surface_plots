# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from surface_plots import setup, show, set_title, plot_parametric_surface, plot_parametric_wireframe, plot_tangent_vector
from various_surfaces import cylinder

radius = 2.0
height = 4.0

gfuncs = cylinder(radius=radius, height=height)

fig = setup()
# This is a half cylinder.
plot_parametric_wireframe(fig, gfuncs, 
                            u_range=(0, np.pi), v_range=(0, height),
                            u_resolution=20, v_resolution=5, include="u", color="r")
plot_parametric_wireframe(fig, gfuncs, 
                            u_range=(0, np.pi), v_range=(0, height),
                            u_resolution=20, v_resolution=5, include="v", color="b")
plot_tangent_vector(fig, gfuncs, u=[0.0], v=[0.0], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[0.0], v=[0.0], direction="v", scale=1.0, color="yellow")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="v", scale=1.0, color="yellow")
set_title(fig, "Cylinder, half, parametric coordinate curves")
show(fig)

fig = setup()
# This is a spherical cap, not a full sphere. The internal angle v is limited to pi/4.
plot_parametric_surface(fig, gfuncs, 
                            u_range=(0, np.pi), v_range=(0, height),
                            u_resolution=32, v_resolution=15, color=None)
set_title(fig, "Cylinder, half, surface")
show(fig)