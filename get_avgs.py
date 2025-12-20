import numpy as np

# def get_mag_angle_avgs(
#         mag_df,
#         angle_df,
#         dx_step,
#         dy_step,
#         # start_x=int(200+30*np.sqrt(2)+20),
#         # start_y=int(200-30*np.sqrt(2)-20),
#         start_x = 230+14-1,
#         start_y = 170-14+1,
#         center_x=200,
#         center_y=200,
#         diag_length=60
#     ):


#     # Convert to NumPy
#     mag = mag_df.values
#     ang = angle_df.values

#     assert mag.shape == ang.shape, "Shapes must match"
#     H, W = mag.shape

#     # Starting coordinates
#     x = start_x
#     y = start_y

#     r_list = []
#     avg_mag_list = []
#     avg_ang_list = []

#     # Check whether slice stays inside matrix bounds
#     def window_in_bounds(x, y):
#         end_x = x + dx_step * diag_length
#         end_y = y + dy_step * diag_length
#         return (0 <= x < W) and (0 <= y < H) and \
#                (0 <= end_x < W) and (0 <= end_y < H)

#     while window_in_bounds(x, y):

#         diag_mag = []
#         diag_ang = []

#         # Collect values along the angled line
#         for k in range(diag_length):
#             col = x + k * dx_step
#             row = y + k * dy_step
#             print(row, col)
#             print(mag[row, col])
#             diag_mag.append(mag[row, col])
#             diag_ang.append(ang[row, col])

#         # Edge to center distance
#         mid_x = x 
    
#         mid_y = y 
    

#         # Distance from the global center
#         dist = np.sqrt((mid_x-center_x)**2 + (mid_y-center_y)**2)

#         r_list.append(dist)
#         avg_mag_list.append(np.mean(diag_mag))
#         avg_ang_list.append(np.mean(diag_ang))

#         # Move the slice 
#         x += dx_step
#         y -= dy_step

#     return r_list, avg_mag_list, avg_ang_list


# def get_B_angle_per_cell(
#         B_df,
#         dx_step,
#         dy_step,
#         start_x,
#         start_y,
#         center_x=200,
#         center_y=200,
#         radius=60
#     ):

#     # Convert to NumPy
#     B = B_df.values

#     H, W = B.shape

#     x = start_x
#     y = start_y

#     r_list = []
#     B_list = []

  
#     while np.abs(x) < W and np.abs(y) < H and x >= 0 and y >= 0:
#         col = x
#         row = y
        
#         if dx_step==1 and dy_step==0:
#             r = np.sqrt((x + radius/2 - center_x)**2 +(y - center_y)**2)
#         elif dx_step==0 and dy_step==-1:
#             r = np.sqrt((x - center_x)**2 +(y - radius/2 - center_y)**2)
#         elif dx_step==1 and dy_step==-1:
#             rx = x - (center_x + 30/np.sqrt(2)) # rx = x - (center_x + a*cos(theta))
#             ry = y - (center_y - 30/np.sqrt(2)) # ry = y - (center_y - b*sin(theta))
#             # make sure the code also works for other quadrants
#             r = np.sqrt(rx**2 + ry**2) + 60
#         else:
#             r = x*0
        
#         print(r)
      
#         # Use iloc for pandas
#         B_list.append(B_df.iloc[row, col])

#         print(f"{row, col}: {B[row, col]}")

#         r_list.append(r)

#         x += dx_step
#         y += dy_step

#     return r_list, B_list

def get_B_angle_per_cell(
        B_df,
        theta,
        start_x,
        start_y,
        a,
        b,
        cellsize,
        max_length,
        center_x=200,
        center_y=200,
    ):

    # Convert to NumPy
    B = B_df.values

    H, W = B.shape

    x = start_x
    y = start_y
    rad = np.radians(theta)


    X = np.arange(start=cellsize*np.cos(x), stop=max_length*cellsize*np.cos(x)+1, step=cellsize*np.cos(x))
    int_X = np.int64(X)
    Y = np.arange(start=cellsize*(-np.sin(rad)), stop=max_length*cellsize*(-np.sin(rad))-1, step=cellsize*(-np.sin(rad))) 
    int_Y = np.int64(Y)
    print(X,Y)
    # get unique pair x and Y
    # make sure the code also works for other quadrants, ints
    # make heatmap visualization of which cells are highlighted for angles

    # run LLG simulation example on mm3 run several frames, get several colored time plots of field


    # dx_step = cellsize*int(np.round(np.cos(rad)))
    # dy_step = cellsize*int(np.round(-np.sin(rad))) 
    

    r_list = []
    B_list = []

  
    # while np.abs(int_X) < W and np.abs(int_Y) < H and int_X >= 0 and int_Y >= 0:
    col = int_X + center_x
    row = int_Y + center_y
        

    rx = int_X
    ry = int_Y
    r = np.sqrt(rx**2 + ry**2) + 60
    
        
    print(r)
      
    # Use iloc for pandas
    B_list.append(B_df.iloc[row, col])

    print(f"{row, col}: {B[row, col]}")

    r_list.append(r)


    return r_list, B_list

def get_angle_per_cell(Bx, By):
    Bx_arr = np.array(Bx)
    By_arr = np.array(By)
    angle_list = np.arctan2(By_arr, Bx_arr)
    return angle_list