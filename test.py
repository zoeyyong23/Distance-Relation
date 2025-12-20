
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from plotter import plot_mag_angle_graph, plot_angle_graph, plot_B_field_graph


dfx = pd.read_csv("B_demag_X_00000.csv")
dfy = pd.read_csv("B_demag_Y_00000.csv")
dfmag = pd.read_csv("B_demag000000 - B_demag_Magnitude_Matrix.csv")


def edge_coord(r_a, r_b, theta, center_x, center_y):
    edge_x = center_x + r_a*np.cos(rad)
    edge_y = center_y - r_b*np.sin(rad)

    return edge_x, edge_y

def get_B_angle_per_cell(
        B_df,
        theta,
        cellsize,
        max_length,
        r_a,
        r_b,
        center_x=200,
        center_y=200,
        window_width=400,
        window_height=400
    ):

    # Convert to NumPy
    B = B_df.values
    H, W = B.shape

    rad = np.radians(theta)

   
    # get unique pair x and Y
    # make sure the code also works for other quadrants, ints
    # make heatmap visualization of which cells are highlighted for angles

    # run LLG simulation example on mm3 run several frames, get several colored time plots of field

    dx = np.cos(rad)
    dy = -np.sin(rad)
    steps = max_length
    edge_x, edge_y = edge_coord(r_a, r_b, rad, center_x, center_y)
    start_x = edge_x + 20*np.cos(rad)
    start_y = edge_y - 20*np.sin(rad)

    r_list = []
    B_list = []
    # start_x = int(np.round(200 + c_to_edge_dist_20*np.cos(rad)))
    # start_y = int(np.round(200 + c_to_edge_dist_20*-np.sin(rad)))
    x = start_x
    y = start_y
    heatmap = np.zeros_like(B, dtype=float)
    prev_row = None
    prev_col = None
    for step in range(steps):
        row = int(round(y))
        col = int(round(x))

        if row < 0 or row >= H or col < 0 or col >= W:
            break

        if (row, col) != (prev_row, prev_col):
            # dist to center

            r = np.sqrt(((col - edge_x) * cellsize)**2 + ((row - edge_y) * cellsize)**2)
            B_list.append(B[row, col])
            print(row, col)
            r_list.append(r)

            heatmap[row, col] = 1

            prev_row = row
            prev_col = col

        x += dx
        y += dy




    return r_list, B_list, heatmap

# Change angle here ___________________________________
theta = 60
center_x = 200
center_y = 200
r_a = 30
r_b = 30
rad = np.radians(theta)


# Change data frame here_______________________________
r_list, B_list, heatmap = get_B_angle_per_cell(dfmag, theta, 1, 60, 30, 30)
fig, ax = plt.subplots(1,2)
fig.subplots_adjust(wspace=0.4)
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
ax[1].plot(r_list, np.array(B_list)*10**4)

plt.tight_layout()
plt.show()