import numpy as np
import matplotlib.pyplot as plt

def plot_mag_angle_graph(r, mag_vals, angle_vals, title, convert=True, show=True):
    
    r = np.array(r)
    mag_vals = np.array(mag_vals)
    angle_vals = np.array(angle_vals)

    assert len(r) == len(mag_vals) == len(angle_vals), "Input arrays must match in length"

    if convert:
        B_demag_mag_oe = mag_vals * 1e4   
        angle_deg = angle_vals * 180 / np.pi
    else:
        B_demag_mag_oe = mag_vals
        angle_deg = angle_vals

    fig, ax = plt.subplots(2, 1, figsize=(6, 8))
    
    ax[0].plot(r, B_demag_mag_oe)
    ax[0].set_xlabel("Distance from Edge")
    ax[0].set_ylabel("Magnetostatic Field (Oe)")
    ax[0].set_title(title)

    ax[1].plot(r, angle_deg)
    ax[1].set_xlabel("Distance from Edge")
    ax[1].set_ylabel("Angle (deg)")

    plt.tight_layout()

    if show:
        plt.show()

    return fig, ax


def plot_B_field_graph(r, B_field_vals, title, convert=True, show=True):
    r = np.array(r)
    B_vals = np.array(B_field_vals)
    if convert:
        B_demag_mag_oe = B_vals * 10**4  
    else:
        B_demag_mag_oe = B_vals
    fig, ax = plt.subplots(figsize=(5,4))
    ax.plot(r-60, B_demag_mag_oe)
    ax.set_xlabel("Distance from Edge (nm)")
    ax.set_ylabel("Magnetostatic Field (Oe)")
    ax.set_title(title)
    xmin, xmax = ax.get_xlim()
    ticks = np.arange(20, xmax, 40)  
    ax.set_xticks(ticks)

    plt.tight_layout()

    if show:
        plt.show()

    return fig, ax

def plot_angle_graph(r, angle_vals, title, convert=True, show=True):
    r = np.array(r)
    angle_deg = np.array(angle_vals)
    if convert:
        angle_deg = angle_vals * 180 / np.pi
    else:
        angle_deg = angle_vals
    fig, ax = plt.subplots(figsize=(5,4))
    ax.plot(r-60, angle_deg)
    ax.set_xlabel("Distance from Edge (nm)")
    ax.set_ylabel("Field Angle (deg)")
    ax.set_title(title)
    xmin, xmax = ax.get_xlim()
    ticks = np.arange(20, xmax, 40)  
    ax.set_xticks(ticks)

    plt.tight_layout()

    if show:
        plt.show()

    return fig, ax