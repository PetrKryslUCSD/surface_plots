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
from scipy.special import sph_harm_y  

def setup():
    fig = plt.figure(dpi=150)
    ax = fig.add_subplot(111, projection='3d')
    return fig

def show(fig):
    ax = fig.get_axes()[0]
    ax.view_init(elev=30, azim=45)
    ax.grid(True, linestyle='--', alpha=0.4)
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
                          rstride=v_stride, cstride=u_stride, alpha=1.0, color=color)
    return fig