import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
 
#Load titanic dataset
url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df= pd.read_csv(url)

#inspect data
print(df.info())
print(df.describe())

#handle missing values
df["Age"]=df["Age"].fillna(df["Age"].median())
df["Embarked"]=df["Embarked"].fillna(df["Embarked"].mode()[0])

#remove duplicates
df=df.drop_duplicates()

# filter data: passenger in first class
first_class=df[df["Pclass"]==1]
print("First class passenger\n",first_class.head())


# bar chart survival rate by class
survival_by_class=df.groupby("Pclass")["Survived"].mean()
survival_by_class.plot(kind="bar",color="skyblue")
plt.title("Survival Rate by class")
plt.ylabel("Survival Rate")
plt.show()

# Histogram: Age distribution
sns.histplot(df["Age"],kde=True,bins=22,color="purple") 
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# scatter plot :Age vs Fare
plt.scatter(df["Age"],df["Fare"],alpha=0.5, color="green")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.show()