#Graph of elips
import matplotlib.pyplot as plt
import numpy as np

s = np.linspace(0,2*np.pi,100)
x = 2*np.cos(s)
y = 1*np.sin(s)

plt.plot(x,y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('graph of an elips')
plt.grid(True)
plt.axis('equal')
plt.show()