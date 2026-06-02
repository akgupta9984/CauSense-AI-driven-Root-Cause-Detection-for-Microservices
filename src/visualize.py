import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/microservice_data.csv")

sns.countplot(x="anomaly", data=df)
plt.title("Anomaly Distribution")
plt.show()