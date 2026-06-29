import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Day":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "New Births":[12,15,11,9,1,9,21]
}
df = pd.DataFrame(data)
plt.bar(df["Day"], df["New Births"],
        color="blue",
        width=0.5,
        edgecolor="black")
print(df)
plt.bar(df["Day"], df["New Births"])
plt.title("Birth Rate of July")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.show()