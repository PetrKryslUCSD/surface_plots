# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:41:36 2026

@author: Petr Krysl
"""

import numpy as np
from numpy.linalg import det
from surface_plots import setup, show, set_title, plot_parametric_surface, plot_parametric_wireframe, plot_tangent_vector
from surface_utilities import metric_tensor, tangent_vector
from various_surfaces import sphere, monge_sphere

gfuncs = sphere(radius=2.0)
u_range=(0, 2*np.pi)
v_range=(0, np.pi/2)
ranges = u_range, v_range
    
# fig = setup()
# # This is a half sphere.
# plot_parametric_wireframe(fig, gfuncs, *ranges,
#                           u_resolution=20, v_resolution=5, include="u", color="cyan")
# plot_parametric_wireframe(fig, gfuncs, *ranges,
#                           u_resolution=20, v_resolution=5, include="v", color="yellow")
# for v in np.array([0.0, 0.2, 0.4]) * np.pi:
#     plot_tangent_vector(fig, gfuncs, u=[0.25], v=[v], direction="u", scale=1.0, color="cyan")
#     plot_tangent_vector(fig, gfuncs, u=[0.25], v=[v], direction="v", scale=1.0, color="yellow")
# set_title(fig, "Half sphere, parametric coordinate curves")
# show(fig)

def colorf(gfuncs, U, V):
    c = np.zeros_like(U)
    for j, ignore in np.ndenumerate(U):
        g = metric_tensor(gfuncs, U[j], V[j])
        c[j] = det(g)
    return c

fig = setup()
# This is a spherical cap, not a full sphere. The internal angle v is limited to pi/4.
plot_parametric_surface(fig, gfuncs, *ranges, 
                            u_resolution=32, v_resolution=15,
                            color = colorf)
show(fig)

# radius = 7.0
# gfuncs = monge_sphere(radius=radius)
# u_range=(-radius * 0.6, radius * 0.6)
# v_range=(-radius * 0.6, radius * 0.6)
# ranges = u_range, v_range
# u_resolution=10
# v_resolution=10
# resolutions = u_resolution, v_resolution

# fig = setup()
# # This is a spherical cap on the base of a square.
# plot_parametric_wireframe(fig, gfuncs, *ranges, *resolutions, include="u", color="cyan")
# plot_parametric_wireframe(fig, gfuncs, *ranges, *resolutions, include="v", color="yellow")
# for v in np.array([0.0, 0.2, 0.4, 0.6]) * radius:
#     plot_tangent_vector(fig, gfuncs, u=[0.49 * radius], v=[v], direction="u", scale=1.0, color="cyan")
#     plot_tangent_vector(fig, gfuncs, u=[0.49 * radius], v=[v], direction="v", scale=1.0, color="yellow")
# set_title(fig, "Monge spherical cap, parametric coordinate curves")
# show(fig)
