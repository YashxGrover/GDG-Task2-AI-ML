# Titanic EDA - AI/ML Task 2

This is my GDG AI/ML foundation assignment. I used the Titanic dataset to learn how to explore, clean and visualize data in Python. The project has a Jupyter notebook and separate Python files for each part of the analysis.

## Libraries

- NumPy - numerical calculations
- Pandas - data cleaning and analysis
- Matplotlib - graphs
- Seaborn - statistical visualizations

## Dataset

[Titanic CSV](https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv)

The dataset contains 891 rows and 12 columns, including age, sex, ticket class, fare and survival status.

## Project structure

| File | Work done |
| ---- | --------- |

| `AIML_Task_2_Titanic_EDA.ipynb` | Complete notebook with code, outputs and explanations |

## How to run

Open Terminal in the project folder and set up a Python environment:

To view the notebook:

```bash
python -m notebook
```

Open `AIML_Task_2_Titanic_EDA.ipynb` and run the cells in order.

## Main findings

- 342 out of 891 passengers in the dataset survived (38.38%).
- Female passengers had a higher survival rate than male passengers.
- First-class passengers had the highest survival rate among the ticket classes.
- Missing age values were filled using group medians; this means some ages are estimates.
- Ticket fares varied considerably by passenger class.

This project helped me practice DataFrames, missing-value handling, grouping, statistics, graphs and correlation. Correlation does not prove causation.
