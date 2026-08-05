import seaborn as sns 
import matplotlib.pyplot as plt

sns.set_theme()

datasets=sns.get_dataset_names()
# print(datasets)

tips=sns.load_dataset("tips")
print(tips.head())

sns.relplot(
    data=tips,
    x="total_bill",
    y="tip"
)
plt.show()