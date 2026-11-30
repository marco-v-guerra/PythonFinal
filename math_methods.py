import numpy as np

def least_squares(x_values, y_values):
    """Least squares method for fitting a line to a set of data points."""

    n = len(x_values)

    # Calculate the slope, m, of the best fit line using the least squares formula
    m1 = 0
    m21 = 0
    m22 = 0
    m3 = 0
    m4 = 0

    try:
        for i in range(n):
            x = x_values[i]
            y = y_values[i]

            if x < 0 or x > 100:
                raise ValueError("All x values must be between 0 and 100.")
            if y < 0 or y > 100:
                raise ValueError("All y values must be between 0 and 100.")
        
            m1 += n * x * y
            m21 += x
            m22 += y
            m3 += x ** 2
            m4 += x
            
        m2 = m21 * m22
        m3 = m3 * n
        m4 = m4 * m4

        m = (m1 - m2) / (m3 - m4)

        if np.isnan(m) or np.isinf(m):
            raise ValueError("Error in calculating the slope.")

        # Calculate the y-intercept, b, of the best fit line using the least squares formula
        b1 = 0
        b2 = 0

        for y in y_values:
            b1 += y / n

        for x in x_values:
            b2 += m * x / n

        b = b1 - b2

        print(f"Least Squares Line: y = {m:.4f}x + {b:.4f}")  # Print the equation of the best fit line

        return m, b # Return the slope and y-intercept of the best fit line

    except ValueError as e:
        print(f"Error: {e}")
        return None, None

    
def linear_interpolation(x_values, y_values, x):
    """Linear interpolation method for estimating values between known data points."""
    
    try:
        # Ensure that the input arrays are numpy arrays for easier maniupulation
    
        x_values = np.array(x_values)
        y_values = np.array(y_values)

        # Find the indices of the interval that contains the input x value
        idx = np.searchsorted(x_values, x) - 1

        # Handle edge cases where x is outside the range of x values
        if x < 0 or x > 100:
            raise ValueError("Input x is outside the range of accepted x values (0 to 100).")
    except ValueError as e:
        print(f"Error: {e}")
        return None

    # Perform linear interpolation using the two nearest data points
    x0, x1 = x_values[idx], x_values[idx + 1]
    y0, y1 = y_values[idx], y_values[idx + 1]

    m = (y1 - y0) / (x1 - x0)  # Calculate the slope
    y = y0 + m * (x - x0)  # Calculate the interpolated y value

    return y # Return the interpolated value

def linear_interpolation_lines(x_values, y_values):
    """Generate the lines for linear interpolation between each pair of data points."""

    # Ensure that the input arrays are numpy arrays for easier manipulation
    x_values = np.array(x_values)
    y_values = np.array(y_values)

    # Initialize the lists to hold the slopes and intercepts of the line segments
    slopes = []
    intercepts = []

    # Calculate the slope and intercept for each pair of data points
    for i in range(len(x_values) - 1):
        x0, x1 = x_values[i], x_values[i + 1]
        y0, y1 = y_values[i], y_values[i + 1]

        m = (y1 - y0) / (x1 - x0) # Calculate the slope
        b = y0 - m * x0 # Calculate the y-intercept

        slopes.append(m) # Append the slope to the list
        intercepts.append(b) # Append the y-intercept to the list

    return slopes, intercepts # Return the lists of slopes and intercepts
    

def bisection(func, a, b, tol=0.1, max_iter=30):
    """Bisection method for finding roots of a function over well defined intervals."""
    try:
        xl = a
        xu = b
        xm = (xl + xu) / 2.0

        # Check if the difference between the upper and lower bounds is within the given tolerance
        if abs(xu - xl) < tol:
            print(30 - max_iter, "iterations")
            return xm
        # If the difference between the bounds is not within tolerance, continue bisection
        else:
            # Checks current interval for a sign change
            if func(xm) * func(xl) <= 0:
                # If the function changes sign between xl and xm, the root lies in that interval
                xu = xm
            else:
                # If the function does not change sign between xl and xm, the root lies in the other interval
                xl = xm
            if max_iter <= 0:
                raise ValueError("Maximum number of iterations reached without convergence.")

            # Recursively call the bisection method with the updated bounds
            return bisection(func, xl, xu, tol, max_iter - 1)
    except ValueError as e:
        print(f"Error: {e}")
        return None

