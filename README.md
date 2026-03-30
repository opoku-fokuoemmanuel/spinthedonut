# 🍩 Spinning ASCII Donut

A terminal-rendered 3D spinning donut built from scratch in Python — no graphics library, just math, NumPy, and ASCII characters.

```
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
```
## 🎥 Demo
<p align="center">
  <img src="assets/donut.gif" width="450"/>
</p>

## What is this?

This is an implementation of the classic "donut.c" — a 3D torus rendered entirely in ASCII characters inside your terminal. Unlike the original C version, this one is built the "right" way: using proper 3D geometry, rotation matrices, perspective projection, and a z-buffer.

## How to run

```bash
git clone https://github.com/opoku-fokuoemmanuel/spinthedonut
cd spinthedonut
pip install numpy colorama
python spinthedonut.py
```

## How it works

This is the interesting part. There are four stages to rendering a 3D donut in a terminal:

### 1. Parametric Surface — Building the Torus

A torus (donut shape) is defined by two angles:
- **θ (theta)** — goes around the main ring
- **φ (phi)** — goes around the tube

For every combination of θ and φ, the 3D coordinates of a point on the surface are:

```
x = (R + r·cos φ) · cos θ
y = (R + r·cos φ) · sin θ
z =  r · sin φ
```

Where `R = 2` is the distance from the center of the donut to the center of the tube, and `r = 1` is the radius of the tube itself. We use `np.meshgrid` to generate a full grid of (θ, φ) combinations, giving us ~10,000 surface points at once.

### 2. Rotation Matrices — Spinning the Donut

To spin the donut, we apply two rotation matrices on every frame — one around the X-axis (angle `A`) and one around the Z-axis (angle `B`). A rotation matrix is just a way of expressing "rotate every point in 3D space by this angle around this axis" as a matrix multiplication:

```python
# Rotation about X-axis
R_x = [[1,  0,    0  ],
        [0,  cos A, -sin A],
        [0,  sin A,  cos A]]
```

Because all 10,000 points are stacked as a NumPy array, we rotate all of them in a single `points @ R.T` operation — no loops needed.

### 3. Perspective Projection — 3D → 2D

The rotated 3D points need to be flattened onto a 2D screen. We simulate a camera sitting at a distance from the donut and use perspective division:

```
x_projected = x / z_camera
y_projected = y / z_camera
```

Points further from the camera appear smaller — exactly how a real eye or lens works. We then scale and clip the result to fit the terminal dimensions.

### 4. Lighting + Z-Buffer — Shading and Depth

**Lighting:** Each surface point has a surface normal (a vector pointing outward). We take the dot product of that normal with a fixed light direction vector. A surface facing the light gets a value close to 1 (bright); one facing away gets 0 (dark). That brightness value maps to a character in:

```
ASCII_CHARS = '.,-~:;=!*#$@'
```

...from darkest (`.`) to brightest (`@`).

**Z-Buffer:** Multiple 3D points can project to the same pixel. The z-buffer keeps track of the depth of the closest point drawn at each pixel — so closer surfaces always paint over farther ones correctly.

## Tech stack

- **Python 3**
- **NumPy** — vectorised 3D maths (rotation, projection, lighting all run without Python loops)
- **colorama** — terminal color output

## Inspiration

The original `donut.c` by Andy Sloane (2006) — a legendary piece of code that fits the entire render pipeline in a single obfuscated C function. This Python version unpacks that same pipeline into readable, structured code with proper separation of concerns.

## Author

Emmanuel Opoku Fokuo — [github.com/opoku-fokuoemmanuel](https://github.com/opoku-fokuoemmanuel)
