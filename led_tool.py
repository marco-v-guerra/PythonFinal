import matplotlib.pyplot as plt
import numpy as np
import math_methods as mm

_SAMPLE_DUTY_CYCLES = [0,25, 50, 75, 100] # X Values
_SAMPLE_BRIGHTNESS_LEVELS = [0, 15, 40, 70, 100] # Y Values

def plot_least_squares_line(x_values, y_values, title="Least Squares Line Fit", xlabel="Duty Cycle (%)", ylabel="Brightness Level (%)"):
    """Plot the least squares line along with the original data points."""

    # Calculate the least squares line parameters
    m, b = mm.least_squares(x_values, y_values)

    # Generate x values for the line
    x_line = np.linspace(min(x_values), max(x_values), 100)
    y_line = m * x_line + b

    # Create the plot
    plt.figure(figsize=(10, 6))
    plt.scatter(x_values, y_values, color="blue", label="Data Points")
    plt.plot(x_line, y_line, color="red", label=f"Least Squares Line")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid()
    plt.show()

def plot_linear_interpolation(x_values, y_values, x, title="Linear Interpolation", xlabel="Duty Cycle (%)", ylabel="Brightness Level (%)"):
    """Plot the linear interpolation along with the original data points."""

    # Calculate the interpolated y value
    y_interpolated = mm.linear_interpolation(x_values, y_values, x)

    # Calculate the slopes, intercepts, and locations of the line segments
    x_line = np.array(x_values)
    slopes, intercepts = mm.linear_interpolation_lines(x_values, y_values)

    # Create the plot
    plt.figure(figsize=(10, 6))
    plt.scatter(x_values, y_values, color="blue", label="Data Points")
    plt.scatter(x, y_interpolated, color="green", label=f"Interpolated Point ({x}, {y_interpolated:.2f})")
    for i in range(len(slopes)):
            x_segment = np.linspace(x_line[i], x_line[i + 1], 100)
            y_segment = slopes[i] * x_segment + intercepts[i]
            plt.plot(x_segment, y_segment, color="orange", alpha=0.5, label="Linear Interpolation Line" if i == 0 else "")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid()
    plt.show()

def brightness_function_interval(x_values, y_values, brightness):
     """Function to calculate a function for the brightness based on the duty cycle range."""
     # Select the appropriate duty cycle range based on the input
     for i in range(len(y_values) - 1):
          if y_values[i] <= brightness <= y_values[i + 1]:
               x0, x1 = x_values[i], x_values[i + 1]
               y0, y1 = y_values[i], y_values[i + 1]
               m = (y1 - y0) / (x1 - x0) # Calculate the slope
               b = y0 - m * x0 # Calculate the y-intercept
               return m, b # Return the slope and y-intercept for the selected range
     raise ValueError("Brightness is outside the range of the provided data.")

def brightness_function(x, m, b):
     """Function to calculate the brightness based on the duty cycle."""
     return m * x + b
     
def recommend_duty_cycle(target_brightness, x_values, y_values):
    """Recommend a duty cycle based on the desired brightness level"""
    # Ensure that the target brightness is within the specified limits
    if target_brightness < 0 or target_brightness > 100:
        raise ValueError("Target brightness must be between 0 and 100.")
     # Use bisection method to find the duty cycle that corresponds to the desired brightness
    m, b = brightness_function_interval(x_values, y_values, target_brightness)

    duty_cycle = mm.bisection(lambda x: brightness_function(x, m, b) - target_brightness, 0, 100)

    print(f"Recommended Duty Cycle for Brightness {target_brightness}%: {duty_cycle:.2f}%")

     


if __name__ == "__main__":
    # plot_least_squares_line(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)
    # plot_linear_interpolation(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS, 62.5)  # Example interpolation at x = 62.5

    recommend_duty_cycle(55, _SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)  # Example recommendation for brightness = 55%