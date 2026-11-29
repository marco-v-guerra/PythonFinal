import numpy as np

def least_squares(x_values, y_values):
    """Least squares method for fitting a line to a set of data points."""

    n = len(x_values)

    # Calculate the slope, m, of the best fit line using the least squares formula
    m1 = 0
    m2 = 0
    m3 = 0
    m4 = 0

    for i in range(n):
        x = x_values[i]
        y = y_values[i]

        if x < 0 or x > 100:
            raise ValueError("All x values must be between 0 and 100.")
        if y < 0 or y > 100:
            raise ValueError("All y values must be between 0 and 100.")
        
        m1 += n * x * y
        m2 += x * y
        m3 += n * x ** 2
        m4 += x
            

    m4 = m4 ** 2

    m = (m1 - m2) / (m3 - m4)

    # Calculate the y-intercept, b, of the best fit line using the least squares formula
    b1 = 0
    b2 = 0

    for y in y_values:
        b1 += y / n

    for x in x_values:
        b2 += m * x / n

    b = b1 - b2

    return m, b # Return the slope and y-intercept of the best fit line
    

        
        

    # Calculate the slope, m, of the best fit line using the least squares formula

def linear_interpolation(x_values, y_values, x):
    """Linear interpolation method for estimating values between known data points."""
    
    # Ensure that the input arrays are numpy arrays for easier maniupulation

    x_values = np.array(x_values)
    y_values = np.array(y_values)

    # Find the indices of the interval that contains the input x value
    idx = np.searchsorted(x_values, x) - 1

    # Handle edge cases where x is outside the range of x values
    if x < 0 or x > 100:
        raise ValueError("Input x is outside the range of accepted x values (0 to 100).")

    # Perform linear interpolation using the two nearest data points
    x0, x1 = x_values[idx], x_values[idx + 1]
    y0, y1 = y_values[idx], y_values[idx + 1]

    m = (y1 - y0) / (x1 - x0)  # Calculate the slope
    y = y0 + m * (x - x0)  # Calculate the interpolated y value

    return y # Return the interpolated value
    

def bisection(func, a, b, tol=1e-5):
    """Bisection method for finding roots of a function over well defined intervals."""

    xl = a
    xu = b
    xm = (xl + xu) / 2.0

    # Check if the difference between the upper and lower bounds is within the given tolerance
    if abs(xu - xl) < tol:
        return xm
    # If the difference between the bounds is not within tolerance, continue bisection
    else:
        # Checks current interval for a sign change
        if func(xm) * func(xl) < 0:
            # If the function changes sign between xl and xm, the root lies in that interval
            xu = xm
        else:
            # If the function does not change sign between xl and xm, the root lies in the other interval
            xl = xm

        # Recursively call the bisection method with the updated bounds
        return bisection(func, xl, xu, tol)

