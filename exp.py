import matplotlib.pyplot as plt
import numpy as np

# 1. Generate 400 points between -4 and 4
x = np.linspace(-4, 4, 400)

# 2. Calculate exponential values (y = e^x)
y = np.exp(x)

# 3. Create the plot
plt.figure(figsize=(7, 5))
plt.plot(x, y, label="$y = e^x$", color="green", linewidth=2)

# Highlight key points: The Y-intercept is always (0, 1) because e^0 = 1
plt.scatter(0, 1, color="orange", zorder=5, label="Y-intercept (0,1)")

# 4. Add styling
plt.title("Exponential Growth Graph ($y = e^x$)")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.axhline(0, color="red", linewidth=1 )
plt.axvline(0, color="red", linewidth=1)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()

# 5. Display the chart
plt.show()
