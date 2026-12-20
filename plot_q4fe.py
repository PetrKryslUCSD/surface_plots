# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from surface_plots import setup, show, set_title, plot_parametric_surface, plot_parametric_wireframe, plot_tangent_vector
from various_surfaces import q4fe

radius = 2.0
height = 4.0

gfuncs = q4fe(np.array([[0, 0, 0], [5, 0, 0], [3, 4, 0], [-1, 4, 2]]))
A = 1.0
gfuncs = q4fe(np.array([[0, 0, 0], [A, 0, 0], [A, A, 0], [0, A, 0]]))

fig = setup()
plot_parametric_wireframe(fig, gfuncs, 
                            u_range=(-1, 1), v_range=(-1, 1),
                            u_resolution=5, v_resolution=5, include="u", color="cyan")
plot_parametric_wireframe(fig, gfuncs, 
                            u_range=(-1, 1), v_range=(-1, 1),
                            u_resolution=5, v_resolution=5, include="v", color="yellow")
plot_tangent_vector(fig, gfuncs, u=[0.0], v=[0.0], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[0.0], v=[0.0], direction="v", scale=1.0, color="yellow")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="v", scale=1.0, color="yellow")
set_title(fig, "Q4 FE, parametric coordinate curves")
show(fig)

fig = setup()
plot_parametric_surface(fig, gfuncs, 
                            u_range=(-1, 1), v_range=(-1, 1),
                            u_resolution=5, v_resolution=5, color='r')
set_title(fig, "Q4 FE, surface")
show(fig)