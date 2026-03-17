# 2D Heat Conduction Analysis: FDM vs Exact Solution

A Python program that solves the 2D steady-state heat conduction equation for a rectangular plate. This tool computes both the numerical solution using the **Finite Difference Method (FDM)** and the **Exact Analytical Solution** (using Fourier series), compares them, and exports the results for further analysis.

## Features
* **Numerical Solver:** Uses an iterative Finite Difference approach to approximate temperature distribution.
* **Analytical Solver:** Computes the exact solution using a Fourier series expansion for accurate result.
* **Error Analysis:** Calculates the absolute error matrix (|FDM - Exact|).
* **CSV Export:** Automatically saves the computed matrices into easy-to-read `.csv` files.

**Boundary Conditions:**
* **Left, Right, and Bottom edges:** Maintained at a constant temperature at T1.
* **Top edge:** Maintained at a constant temperature T2.

##  Prerequisites
To run this script, you need Python installed on your system along with the `numpy` library.

Install the required library using pip:
```bash
pip install numpy
