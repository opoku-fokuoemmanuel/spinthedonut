donut = """"
         ,cos();main(){float A=
       0,B=0,i,j,z[1760];char b[
     1760];printf("\x1b[2J");for(;;
  ){memset(b,32,1760);memset(z,0,7040)
  ;for(j=0;6.28>j;j+=0.07)for(i=0;6.28
 >i;i+=0.02){float c=sin(i),d=cos(j),e=
 sin(A),f=sin(j),g=cos(A),h=d+2,D=1/(c*
 h*e+f*g+5),l=cos      (i),m=cos(B),n=s\
in(B),t=c*h*g-f*        e;int x=40+30*D*
(l*h*m-t*n),y=            12+15*D*(l*h*n
+t*m),o=x+80*y,          N=8*((f*e-c*d*g
 )*m-c*d*e-f*g-l        *d*n);if(22>y&&
 y>0&&x>0&&80>x&&D>z[o]){z[o]=D;;;b[o]=
 ".,-~:;=!*#$@"[N>0?N:0];}}/*#****!!-*/
  printf("\x1b[H");for(k=0;1761>k;k++)
   putchar(k%80?b[k]:10);A+=0.04;B+=
     0.02;}}/*****####*******!!=;:~
       ~::==!!!**********!!!==::-
         .,~~;;;========;;;:~-.
             ..,--------,*/
             """

import numpy as np 

R = 2 # the major radius (the distance from the center to the tube)
r = 1 # the radius of the tube itself

# screen parameters
WIDTH, HEIGHT = 80, 40
ASCII_CHARS = '.,-~:;=!*#$@' # from dark to bright

# Rotattion angles
A, B = 0.0, 0.0

# get the parameters for the coordinates of the torus 
# x = (R + cos(theta))cos(phi)
# y = (R + cos(theta))sin(phi)
# z = rsin(phi)

theta = np.linspace(0, 2 * np.pi, 100) # angle in the main cirlce
phi = np.linspace(0, 2 * np.pi, 100) # angle in the tube 

# create a grid so the the array is like stacked up bi 
theta_grid, phi_grid = np.meshgrid(theta, phi)

# flatten out the points such that the stack up stuff follow eachother 
theta_flat = theta_grid.flatten()
phi_flat = phi_grid.flatten()

# then we compute the 3d coordinates 
x = (R + r * np.cos(phi_flat)) * np.cos(theta_flat)
y = (R + r * np.cos(phi_flat)) * np.sin(theta_flat)
z = r * np.sin(phi_flat)

# not that this makes x, y, z numpy arrays of values 

# then we stack into a nx3 array 
points = np.column_stack([x, y, z])

# then we compute the normals with the same theta and phi 
nx = np.cos(phi_flat) * np.cos(theta_flat)
ny = np.cos(phi_flat) * np.sin(theta_flat)
nz = np.sin(phi_flat)

# then we stack them just as i did with the points 

normals = np.column_stack([nx, ny, nz])

# then we work on the rotation matrices 

def rotate_x(angle, points):
    """Rotate points about the x-axis"""

    c, s = np.cos(angle), np.sin(angle)
    R = np.array([
        [1, 0, 0],
        [0, c, -s],
        [0, s, c]
        ])
    return points @ R.T

def rotate_y(angle, points):
    """Rotate points about the y-axis"""

    c, s = np.cos(angle), np.sin(angle)
    R = np.array([
        [c, 0, s],
        [0, 1, 0],
        [-s, 0, c]
        ])
    return points @ R.T

def rotate_z(angle, points):
    """Rotate points about the z-axis"""

    c, s = np.cos(angle), np.sin(angle)
    R = np.array([
        [c, -s, 0],
        [s, c, 0],
        [0, 0, 1]
        ])
    return points @ R.T


def project_to_screen(points, distance = 5, width = WIDTH, height = HEIGHT):
    """
    project 3d points to 2d points 
    
    :param points: the points from the parameterisation
    :param distance: distance from screen
    :param width: the width of the screen 
    :param height: the height of the screen 

    Returns :
        screen_x, screen_y : pixel coordinates 
        depth: z-depth for z buffering 
    """

    x, y, z, = points[:, 0], points[:, 1], points[:, 2]

    # move camera away
    z_camera = z + distance

    # avoid division by zero 
    z_camera = np.maximum(z_camera, 0.1)

    # perspective projection 
    x_proj = x / z_camera
    y_proj = y / z_camera

    # scale it to fit the screen 
    screen_x = np.clip(((x_proj + 1) * width / 2).astype(int), 0, width - 1)
    screen_y = np.clip(((y_proj + 1) * height / 2).astype(int), 0, height - 1)

    return screen_x, screen_y, z_camera

def calculate_lighting(normals):
    # we define the light direction 
    light_direction = np.array([0, -1, -1])

    # we normalise the vector to a unit vector 
    light_direction = light_direction / np.linalg.norm(light_direction)

    # we calculate the brightness for each point 
    # this is done by doing the dot of the normal and the light direction
    brightness = normals @ light_direction

    # we clamp the negative values to 0 since we don't have negative lighting
    brightness = np.maximum(brightness, 0)

    return brightness

# now we move on to rendering on the screen 
def render_frame(points, normals, width = WIDTH, height = HEIGHT):

    #initialise the screen and the z_buffer
    screen = [[' '] * width for _ in range(height)]
    zbuffer = np.full((height, width), float('inf'))

    # rotate the points and normals
    # points 
    points_rotated = rotate_x(A, points)
    points_rotated = rotate_z(B, points_rotated)
    # normals 
    normals_rotated = rotate_x(A, normals)
    normals_rotated = rotate_z(B, normals_rotated)

    # project
    screen_x, screen_y, depth = project_to_screen(points_rotated)
    brightness = calculate_lighting(normals_rotated)

    # render the points
    for x, y, z, b in zip(screen_x, screen_y, depth, brightness):
        if z < zbuffer[y, x]: # if this point is closer than the current point in the zbuffer
            zbuffer[y, x] = z # update the zbuffer
            char_index = int(b * (len(ASCII_CHARS) - 1)) # get the character index based on brightness
            screen[y][x] = ASCII_CHARS[char_index] # update the screen with the character
    
    return '\n'.join(''.join(row) for row in screen)

# print(render_frame(points, normals))

import time 
import colorama

A = 0
B = 0

while True:
    frame = render_frame(points, normals)
    print(colorama.Fore.RED + '\033[2J\033[H' + frame, end='', flush=True)  # Added flush=True too
    A += 0.04
    B += 0.02
    time.sleep(0.03)

     