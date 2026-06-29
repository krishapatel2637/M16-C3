import numpy as np
import matplotlib.pyplot as plt
day = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
july = [12,15,11,9,1,9,21]
august = [17,5,2,11,1,8,29]
x = np.arange(len(day))
plt.bar(x-0.2, july,
        width=0.4,
        color="blue",
        label="July")
plt.bar(x+0.2, august,
        width=0.4,
        color="red",
        label="August")
plt.xticks(x, day)
plt.title("Birth Rate Comparison")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.legend()
plt.show()