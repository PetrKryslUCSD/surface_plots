# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 08:38:24 2026

@author: Petr Krysl
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.ticker import LinearLocator
from matplotlib.widgets import Slider, Button
from matplotlib.patches import FancyArrowPatch
from matplotlib.patches import Arc, RegularPolygon
from mpl_toolkits.mplot3d.proj3d import proj_transform
from mpl_toolkits.mplot3d.axes3d import Axes3D
from scipy.special import sph_harm_y  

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
    
    return np.array([t_X[0], t_Y[0], t_Z[0]])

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

def setup():
    fig = plt.figure(dpi=150)
    ax = fig.add_subplot(111, projection='3d')
    fig.set_facecolor("#aaaaaa")
    ax.set_facecolor("#aaaaaa")
    return fig

def show(fig):
    ax = fig.get_axes()[0]
    ax.view_init(elev=30, azim=45)
    ax.grid(False, edgecolor="#aaaaaa", linestyle='--')
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor("#aaaaaa")
    ax.yaxis.pane.set_edgecolor("#aaaaaa")
    ax.zaxis.pane.set_edgecolor("#aaaaaa")
    plt.tight_layout(pad=3.0)
    
    # ax.set_title(title, fontsize=16, pad=20)
    ax.set_xlabel('X', fontsize=12, labelpad=15)
    ax.set_ylabel('Y', fontsize=12, labelpad=15)
    ax.set_zlabel('Z', fontsize=12, labelpad=15)
    
    ax.set_aspect("equal")
    plt.show()
    return fig

def set_title(fig, title):
    ax = fig.get_axes()[0]
    ax.set_title(title, fontsize=16, pad=20)
    return fig

def plot_parametric_surface(fig, 
                            gfuncs, 
                            u_range=(0, 2*np.pi), v_range=(0, np.pi),
                            u_resolution=20, v_resolution=10, color=None):
    """
    Plot parametric surface.
    
    Parameters
    ----------
        fig: matplotlib figure object
        gfuncs: dictionary with keys 'X', 'Y', 'Z' mapping to functions (u, v) -> x,y,z
        u_range, v_range: range of the parametric coordinates
        resolution: how many segments along each parametric dimension
        color: color of the surface
        
    """
    # Define the parametric grid
    u = np.linspace(u_range[0], u_range[1], u_resolution)
    v = np.linspace(v_range[0], v_range[1], v_resolution)
    U, V = np.meshgrid(u, v)
    
    # Define the coordinates in the embedding space
    X = gfuncs['X'](U, V)
    Y = gfuncs['Y'](U, V)
    Z = gfuncs['Z'](U, V)
    
    ax = fig.get_axes()[0]
    
    if color is None:
        cmap = cm.viridis
        edgecolor = 'k'
    else:
        cmap = None
        edgecolor = color
        
    surf = ax.plot_surface(X, Y, Z, cmap=cmap, color=color,
                           edgecolor=edgecolor,
                          linewidth=0.5, antialiased=True, 
                          rstride=1, cstride=1, alpha=1.0)
    if color is None:
        fig.colorbar(surf, shrink=0.5, aspect=10, pad=0.1)
    return fig
    


def plot_parametric_wireframe(fig, 
                            gfuncs, 
                            u_range=(0, 1.0), v_range=(0, 1.0),
                            u_resolution=20, v_resolution=10, include="both",
                            color="b"):
    """
    Plot parametric wireframe.
    
    Parameters
    ----------
        gfuncs: dictionary with keys 'X', 'Y', 'Z' mapping to functions (u, v) -> x,y,z
        u_range, v_range: range of the parametric coordinates
        u_resolution, v_resolution: number of segments along each parametric dimension
        include: which parametric coordinate curves to include ("u", "v", "both")
        color: color of the wireframe
        
    """
    stride = 10
    if include == "both" or include == "u":
        u_stride = stride
    else:
        u_stride = 0
    
    if include == "both" or include == "v":
        v_stride = stride
    else:
        v_stride = 0

    # Define the parametric grid
    u = np.linspace(u_range[0], u_range[1], stride * u_resolution)
    v = np.linspace(v_range[0], v_range[1], stride * v_resolution)
    U, V = np.meshgrid(u, v)
    
    # Define the coordinates in the embedding space
    X = gfuncs['X'](U, V)
    Y = gfuncs['Y'](U, V)
    Z = gfuncs['Z'](U, V)
    
    ax = fig.get_axes()[0]
    
    surf = ax.plot_wireframe(X, Y, Z, 
                          linewidth=1, antialiased=True, 
                          rstride=u_stride, cstride=v_stride, alpha=1.0, color=color)
    return fig

# From: https://gist.github.com/WetHat/1d6cd0f7309535311a539b42cccca89c
class _Arrow3D(FancyArrowPatch):

    def __init__(self, x, y, z, dx, dy, dz, *args, **kwargs):
        super().__init__((0, 0), (0, 0), *args, **kwargs)
        self._xyz = (x, y, z)
        self._dxdydz = (dx, dy, dz)

    def draw(self, renderer):
        x1, y1, z1 = self._xyz
        dx, dy, dz = self._dxdydz
        x2, y2, z2 = (x1 + dx, y1 + dy, z1 + dz)
        xs, ys, _ = proj_transform((x1, x2), (y1, y2), (z1, z2), self.axes.M)
        self.set_positions((xs[0], ys[0]), (xs[1], ys[1]))
        super().draw(renderer)

    def do_3d_projection(self, renderer=None):
        x1, y1, z1 = self._xyz
        dx, dy, dz = self._dxdydz
        x2, y2, z2 = (x1 + dx, y1 + dy, z1 + dz)
        xs, ys, zs = proj_transform((x1, x2), (y1, y2), (z1, z2), self.axes.M)
        self.set_positions((xs[0], ys[0]), (xs[1], ys[1]))
        return np.min(zs)


def _arrow3D(ax, x, y, z, dx, dy, dz, *args, **kwargs):
    """Add an 3d arrow to an `Axes3D` instance."""

    arrow = _Arrow3D(x, y, z, dx, dy, dz, *args, **kwargs)
    ax.add_artist(arrow)

setattr(Axes3D, "arrow3D", _arrow3D)

def plot_tangent_vector(fig, gfuncs, u, v, direction="u", scale=1.0, color="cyan"):
    """
    Plot a tangent vector on a parametric surface.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to plot on.
    gfuncs : dict
        The parametric surface functions.
    u : array-like
        The u coordinates of the points where the tangent vectors are plotted.
    v : array-like
        The v coordinates of the points where the tangent vectors are plotted.
    direction : str, optional
        The direction of the tangent vector ("u" or "v"). Default is "u".
    scale : float, optional
        The scale factor for the tangent vector. Default is 1.0.
    color : str, optional
        The color of the tangent vector. Default is "cyan".
    
    Returns
    -------
    fig : matplotlib.figure.Figure
        The figure with the tangent vector plotted.
    """
    u = np.array(u)
    v = np.array(v)
    ax = fig.get_axes()[0]
    p = location(gfuncs, u, v)
    t = tangent_vector(gfuncs, u, v, direction=direction)
    ax.arrow3D(
                p[0],
                p[1],
                p[2],
                scale * t[0],
                scale * t[1],
                scale * t[2],
                mutation_scale=10,
                arrowstyle="-|>",
                shrinkA=0, shrinkB=0,
                linewidth=3,
                color=color,
            )
    return fig