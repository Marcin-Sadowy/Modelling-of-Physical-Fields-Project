# The main equation and initial conditions
The equation governing the shape of the electric field is:
$$
\nabla^2 V + \frac{\rho}{\epsilon_0} = 0
$$
, where V is the electric potential, which in our is two dimensional, so
$$
\nabla^2 = \frac{\delta^2}{\delta x^2} + \frac{\delta^2}{\delta x^2}
$$
The $\rho$ describes the permittivity of free space or the vacuum permittivity, which is a constant equal to: 

$\epsilon_0 = 8.854 \times 10^{-12} \frac{F}{m}$ 

$\rho$ is the volumetric charge density, so: 

$\rho = \frac{dq}{dV}$ 

In our problem, we will have two types of initial condtions. The first type is the Dirichlet type, which just gives us the velue of the potential function V in some fixed coordinate. 

For example:

$V(0, y) = 0, V(10,y) = 1$ 

The other type is the Neumann boundary condition, which specifies the value of the derivative of the potential function at some fixed coordinate, for example: 

$\frac{\delta V}{\delta y}(x,0) = -1, \frac{\delta V}{\delta x}(1,y) = 2$ 

# Weak formulation of the Poisson equation
Now we can move on to deriving the weak formulation of the Poisson equation. Our residual is: 

$$
R(x,y) = \nabla^2 V + \frac{\rho}{\epsilon_0}
$$

Multiplying both sides by a test function v(x,y) we get:

$$
R(x,y)v(x,y) = \nabla^2 V v(x,y) + \frac{\rho}{\epsilon_0} v(x,y)
$$

The weighted residual statement is:

$$
\int_{\Omega} R(x,y)v(x,y) d\Omega = 0
$$

so:

$$
\int_{\Omega}(\nabla^2 V(x,y) v(x,y) + \frac{\rho}{\epsilon_0} v(x,y))d\Omega = 0
$$

Applying integration by parts (or green's first identity) we get:

$$
\int_{\Gamma} \nabla V v d\Gamma - \int_{\Omega} \nabla V \nabla v d\Omega + \int_{\Omega}\frac{\rho}{\epsilon_0}v d\Omega = 0
$$

, where $\Gamma$ represents the boundary of our domain

The boundary can be described as the union of boundaries applied by both types of initial conditions:

$\Gamma = \Gamma_D \cup \Gamma_N$, where $\Gamma_D$ denotes the Dirichlet boundary and $\Gamma_N$ the Neumann boundary.

On $\Gamma_D$, the potential is known, so the test function must vanish, so

v(x,y) = 0

on $\Gamma_N \nabla V = q$, where q is the derivative given in the problem. Therefore our equation changes to:

$$
\int_{\Omega} \nabla V \nabla v d\Omega = \int_{\Omega}\frac{\rho}{\epsilon_0}v d\Omega + \int_{\Gamma_N}q v d \Gamma
$$

# Formulas for the stiffness matrix and the load vector for 2D triangular elements
Derivation of these formulas can be found on Wikamp on presentation Modelling of Physical Fields - First Application of the 2D Finite Element Method on slides 6-33.

The shape functions for a triangular element are:

$\phi_1(x,y) = \frac{1}{2A}(a_1 + b_1 x + c_1 y)$

$\phi_2(x,y) = \frac{1}{2A}(a_2 + b_2 x + c_2 y)$

$\phi_3(x,y) = \frac{1}{2A}(a_3 + b_3 x + c_3 y)$

,where 

$a_1 = x_2 y_3 - x_3 y_2$, $b_1 = y_2 - y_3$, $c_1 = x_3 - x_2$

$a_2 = x_3 y_1 - x_1 y_3$, $b_2 = y_3 - y_1$, $c_2 = x_1 - x_3$

$a_3 = x_1 y_2 - x_2 y_1$, $b_3 = y_1 - y_2$, $c_1 = x_2 - x_1$

and (x1, y1), (x2, y2), (x3, y3) are the vertices of the triangle


The formula for the ij entry of the stiffness Matrix K is:

$$
K_{ij} = \int_{\Omega_{e_k}}(\frac{\delta \phi_i}{\delta x} \frac{\delta \phi_j}{\delta x} + \frac{\delta \phi_i}{\delta y} \frac{\delta \phi_j}{\delta y}) dA
$$
with i, j = 1, 2, 3

The final formula yields:

$$
K_{e_k} = \frac{1}{4A}
\begin{bmatrix}
b_1^2 + c_1^2 & b_1b_2 + c_1c_2 & b_1b_3 + c_1c_3 \\
b_1b_2 + c_1c_2 & b_2^2 + c_2^2 & b_2b_3 + c_2c_3 \\
b_1b_3 + c_1c_3 & b_2b_3 + c_2c_3 & b_3^2 + c_3^2
\end{bmatrix}
$$

,where

$$
A = \frac{1}{2}det(
    \begin{bmatrix}
    1 & x_1 & y_1 \\
    1 & x_2 & y_2 \\
    1 & x_3 & y_3
    \end{bmatrix}
)
$$

The general formula for the load vector is:

$F_i = \int_{\Omega} \frac{\rho}{\epsilon_0} \phi_i d\Omega + \int_{\Gamma_N} q \phi_i d\Gamma_N$
