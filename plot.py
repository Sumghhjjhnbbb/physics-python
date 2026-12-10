

import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

x= [1,2,3,4,5,6,7,8,9,10]
y = [1,4,9,16,25,36,49,64,81,100]
plt.plot(x,y,linewidth = 2,marker = "o",color = "green",linestyle = "dashed", label = "line1")
plt.title("square numbers",fontsize = 20)
plt.xlabel("number", fontsize = 10)
plt.ylabel("squars ", fontsize = 10)
plt.grid(True)
plt.show() 