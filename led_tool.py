from curses.ascii import isdigit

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
    plt.plot(x_line, y_line, color="red", label=f"Least Squares Line, y = {m:.4f}x + {b:.4f}")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid()
    plt.show()

def plot_linear_interpolation(x_values, y_values, x, title="Linear Interpolation", xlabel="Duty Cycle (%)", ylabel="Brightness Level (%)"):
    """Plot the linear interpolation along with the original data points."""
    try:
        if not isinstance(x, (int, float)):
            raise ValueError("Input x value must be a number.")
        if np.isnan(x) or np.isinf(x):
            raise ValueError("Input x value must be a valid number.")
        if x < min(x_values) or x > max(x_values):
            raise ValueError(f"x value {x} is outside the range of the provided data points.")
    except ValueError as e:
        print(f"Error: {e}")
        return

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
    try:
        for i in range(len(y_values) - 1):
            if y_values[i] <= brightness <= y_values[i + 1]:
                x0, x1 = x_values[i], x_values[i + 1]
                y0, y1 = y_values[i], y_values[i + 1]
                m = (y1 - y0) / (x1 - x0) # Calculate the slope
                b = y0 - m * x0 # Calculate the y-intercept
                return m, b # Return the slope and y-intercept for the selected range
        raise ValueError("Brightness is outside the range of the provided data.")
    except ValueError as e:
        print(f"Error: {e}")
        return None, None

def brightness_function(x, m, b):
     """Function to calculate the brightness based on the duty cycle."""
     return m * x + b
     
def recommend_duty_cycle(target_brightness, x_values, y_values):
    """Recommend a duty cycle based on the desired brightness level"""
    # Ensure that the target brightness is within the specified limits
    try:
        if not isinstance(target_brightness, (int, float)):
            raise ValueError("Input x value must be a number.")
        if np.isnan(target_brightness) or np.isinf(target_brightness):
            raise ValueError("Input x value must be a valid number.")
        if target_brightness < 0 or target_brightness > 100:
            raise ValueError(f"Target brightness {target_brightness} is outside the range of the provided data points.")
    except ValueError as e:
        print(f"Error: {e}")
        return

     # Use bisection method to find the duty cycle that corresponds to the desired brightness
    m, b = brightness_function_interval(x_values, y_values, target_brightness)

    if m is None or b is None:
        return

    duty_cycle = mm.bisection(lambda x: brightness_function(x, m, b) - target_brightness, 0, 100)

    print(f"Recommended Duty Cycle for Brightness {target_brightness}%: {duty_cycle:.2f}%")

     


if __name__ == "__main__":
    # plot_least_squares_line(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)
    # plot_linear_interpolation(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS, "a")  # Example interpolation at x = 62.5
    # recommend_duty_cycle("a", _SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)  # Example recommendation for brightness = 55%

    user_input = 0
    while user_input != 4:
        print("\nLED Brightness Control Tool")
        print("Please Select and Option:")
        print("1. Plot Least Squares Line")
        print("2. Plot Linear Interpolation to find Brightness for Desired Duty Cycle")
        print("3. Recommend Duty Cycle for Desired Brightness")
        print("4. Exit")
        try:
            user_input = float(input("Enter your choice (1-4): "))
            if not isinstance(user_input, (int, float)):
                raise ValueError("Input must be a number.")
            print()
            if user_input == 1:
                plot_least_squares_line(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)
            elif user_input == 2:
                duty_cycle = float(input("Enter the desired duty cycle (0-100): "))
                if not isinstance(duty_cycle, (int, float)):
                    raise ValueError("Input duty cycle must be a number.")
                duty_cycle = float(duty_cycle)
                print()
                plot_linear_interpolation(_SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS, duty_cycle)
            elif user_input == 3:
                brightness = float(input("Enter the desired brightness level (0-100): "))
                if not isinstance(brightness, (int, float)):
                    raise ValueError("Input brightness must be a number.")
                print()
                recommend_duty_cycle(brightness, _SAMPLE_DUTY_CYCLES, _SAMPLE_BRIGHTNESS_LEVELS)
            elif user_input == 4:
                print("Exiting the tool. Goodbye!")
            else:
                print("Invalid choice. Please select a valid option (1-4).")
        except ValueError:
            print()
            print("Invalid input. Please enter a number between 1 and 4.")
