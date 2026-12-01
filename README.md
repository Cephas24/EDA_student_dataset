# 🚢 Titanic Dataset – Exploratory Data Analysis

## 📌 Overview

This project explores the Titanic dataset to identify patterns and factors associated with passenger survival.

The dataset contains **891 rows and 12 columns**.

## 🧹 Data Cleaning

- Missing `Age` values filled with the median.
- Missing `Embarked` values filled with the mode.

## 🔍 Key Insights

- First-class passengers had a survival rate of approximately **62%**, compared to **24%** for third-class passengers.
- Most passengers were aged between **20 and 40 years**.
- Higher ticket fares were positively associated with survival.

## 📊 Visualizations

Screenshots of the main visualizations:

![Survival Distribution](screenshots/survival_distribution.png)

![Survival by Passenger Class](screenshots/survival_by_class.png)

![Age Distribution](screenshots/age_distribution.png)

![Fare vs Survival](screenshots/fare_survival.png)

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## 📁 Project Structure

```text
Titanic-EDA/
│
├── Titanic_EDA.ipynb
├── train.csv
└── README.md
```

## ⚙️ Getting Started

```bash
git clone https://github.com/Cephas24/Titanic-EDA.git
cd Titanic-EDA
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook
```

## 👨‍💻 Author

**Kayaba Jean Cephas SANDWIDI**

- GitHub: [Cephas24](https://github.com/Cephas24)
- LinkedIn: [heiscephas](https://www.linkedin.com/in/heiscephas/)

---

*An exploratory data analysis project developed as part of my Data Science learning journey.*
