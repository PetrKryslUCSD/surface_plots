# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from numpy.linalg import det
from surface_plots import (setup, show, set_title, 
plot_parametric_surface, plot_parametric_wireframe, 
plot_tangent_vector)
from surface_utilities import metric_tensor
from various_surfaces import q9fe

radius = 2.0
height = 4.0

gfuncs = q9fe(np.array([[0, 0, 0], [9, 0, 0], [9, 9, 0], [0, 9, 0], 
                        [4.5, 0, 2], [9, 4.5, 2], [4.5, 9, 2], [0, 4.5, 2], 
                        [4.5, 4.5, 2.3]]))
u_range=(-1, 1)
v_range=(-1, 1)
ranges = u_range, v_range

fig = setup()
plot_parametric_wireframe(fig, gfuncs, *ranges,
                            u_resolution=5, v_resolution=5, include="u", color="cyan")
plot_parametric_wireframe(fig, gfuncs, *ranges,
                            u_resolution=5, v_resolution=5, include="v", color="yellow")
plot_tangent_vector(fig, gfuncs, u=[0.25], v=[0.25], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[0.25], v=[0.25], direction="v", scale=1.0, color="yellow")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="u", scale=1.0, color="cyan")
plot_tangent_vector(fig, gfuncs, u=[1.0], v=[0.0], direction="v", scale=1.0, color="yellow")
set_title(fig, "Q9 FE, parametric coordinate curves")
show(fig)

fig = setup()
plot_parametric_surface(fig, gfuncs, *ranges, 
                            u_resolution=15, v_resolution=15, color='r')
set_title(fig, "Q9 FE, surface")
show(fig)


def colorf(gfuncs, U, V):
    c = np.zeros_like(U)
    for j, ignore in np.ndenumerate(U):
        g = metric_tensor(gfuncs, U[j], V[j])
        c[j] = det(g)
    return c

fig = setup()
plot_parametric_surface(fig, gfuncs, *ranges, 
                            u_resolution=32, v_resolution=15,
                            color = colorf)
show(fig)
