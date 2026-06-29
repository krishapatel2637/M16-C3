import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Day":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "New Births":[17,5,2,11,1,8,29]
}
df = pd.DataFrame(data)
plt.bar(df["Day"], df["New Births"],
        color="red",
        width=0.5,
        edgecolor="black")
plt.title("Birth Rate of August")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.show()