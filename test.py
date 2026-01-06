
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from scipy.interpolate import RegularGridInterpolator
from get_avgs import get_angle_per_cell


def edge_coord(r_a, r_b, rad, center_x, center_y):
    """
    Returns (x,y) coordinates of intersection of ray and point on edge of ellipse 
    
    :param r_a: semi-major axis
    :param r_b: semi-minor axis
    :param rad: angle in radians
    :param center_x: x coordinate of center of ellipse
    :param center_y: y coordinate of center of ellipse
    """
    denom = np.sqrt((np.cos(rad)**2)/(r_a**2) +
                    (np.sin(rad)**2)/(r_b**2))
    t = 1.0 / denom
    edge_x = center_x + t * np.cos(rad)
    edge_y = center_y - t * np.sin(rad)
    return edge_x, edge_y


def get_B_angle_per_cell(
        B_dfx,
        B_dfy,
        theta,
        cellsize,
        max_length,
        r_a,
        r_b,
        center_x=200,
        center_y=200,
        offset=20,
        num_samples=400 # adjust to higher number for smoother plotting
    ):

    """
    Returns numpy arrays for radial distance (from cell to center), magnitudes of B-field, angles in radians, and heatmap
    
    :param B_dfx: B_x dataframe
    :param B_dfy: B_y dataframe
    :param theta: angle in degrees
    :param cellsize: cellsize in nm
    :param max_length: max number of cells to step out to
    :param r_a: semi-major axis of ellipse
    :param r_b: semi-minor axis of ellipse
    :param center_x: x coord of center
    :param center_y: y coord of center
    :param offset: first radial distance to start plotting
    :param num_samples: # samples
    """

    # Convert df to values
    Bx_vals = B_dfx.values
    By_vals = B_dfy.values
    # Height and width of entire simulation window
    H, W = Bx_vals.shape
# __________________________________
    # get unique pair x and Y
    # make sure the code also works for other quadrants, ints
    # make heatmap visualization of which cells are highlighted for angles
    # run LLG simulation example on mm3 run several frames, get several colored time plots of field
# __________________________________

    # Bilinear interpolator setup for continuous map of field
    x_coords = np.arange(W)
    y_coords = np.arange(H)
    interp_Bx = RegularGridInterpolator((y_coords, x_coords), Bx_vals, method='linear', fill_value=0)
    interp_By = RegularGridInterpolator((y_coords, x_coords), By_vals, method='linear', fill_value=0)

    # define path
    rad = np.radians(theta)
    edge_x, edge_y = edge_coord(r_a, r_b, rad, center_x, center_y)

    # offset 20 units from edge
    start_x = edge_x + offset*np.cos(rad)
    start_y = edge_y - offset*np.sin(rad)

    # generate path and sample num_samples points along line segment
    distances = np.linspace(0, max_length, num_samples)

    r_list = []
    B_list = []
    angle_list = []
    heatmap = np.zeros_like(Bx_vals, dtype=float)

    # curr_x is the column and curr_y is the row
    for dist in distances:
        curr_x = start_x + dist * np.cos(rad)
        curr_y = start_y - dist * np.sin(rad)

        if 0 <= curr_x < W-1 and 0 <= curr_y < H-1:
            # interpolate B field at this point
            Bval_x = interp_Bx([curr_y, curr_x])[0]
            Bval_y = interp_By([curr_y, curr_x])[0]

            Bmag = np.sqrt(Bval_x**2 + Bval_y**2)
            angle = np.arctan2(Bval_y, Bval_x)

            r_list.append(dist*cellsize)
            B_list.append(Bmag)
            angle_list.append(angle)

            heatmap[int(round(curr_y)), int(round(curr_x))] = dist

        else:
            break

    return np.array(r_list), np.array(B_list), np.array(angle_list), heatmap



dfx = pd.read_csv("B_demag_X_00000.csv")
dfy = pd.read_csv("B_demag_Y_00000.csv")
dfmag = pd.read_csv("B_demag000000 - B_demag_Magnitude_Matrix.csv")



# Change angle here ___________________________________
theta = 60
center_x = 200
center_y = 200
r_a = 30
r_b = 30
offset = 20
rad = np.radians(theta)


# Change data frame here_______________________________
r_list, B_list, angle_list, heatmap = get_B_angle_per_cell(dfx, dfy, theta, cellsize=1, max_length=60, r_a=r_a, r_b=r_b, center_x=center_x, center_y=center_y)
r_plot = r_list + offset
fig, ax = plt.subplots(1,3, figsize=(15,5))
ellipse = Ellipse(
    (center_x, center_y),
    width=2*r_a,
    height=2*r_b,
    angle=0,
    edgecolor='cyan',
    facecolor='none',

)



ax[0].add_patch(ellipse)
im = ax[0].imshow(heatmap, cmap='hot', origin='upper')
ax[0].set_title(rf'Path Heatmap ($\theta = {theta}^\circ$)' )
fig.colorbar(im, ax=ax[0], label='Path')

ax[1].set_xlabel("Distance to Edge (nm)")
ax[1].set_ylabel("B Demag Field (Oe)")
ax[1].plot(r_plot, np.array(B_list)*10**4)

# Plot angles
# np.unwrap for preventing graph from jumping between +180 and -180
angles_deg = np.rad2deg(np.unwrap(angle_list))
ax[2].set_xlabel("Distance to Edge (nm)")
ax[2].set_ylabel("Angle (deg)")
ax[2].plot(r_plot, angles_deg)


plt.tight_layout()
plt.show()
