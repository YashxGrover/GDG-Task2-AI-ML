import numpy as np


def run(df):
    # Calculate passenger counts and survival rates
    survival_counts = df['Survived'].value_counts().reindex([0, 1], fill_value=0)
    survival_percentages = survival_counts / np.sum(survival_counts.to_numpy()) * 100
    gender_counts = df['Sex'].value_counts()
    gender_survival = df.groupby('Sex')['Survived'].mean() * 100
    class_counts = df['Pclass'].value_counts().sort_index()
    class_survival = df.groupby('Pclass')['Survived'].mean() * 100

    print('Survival counts:\n', survival_counts)
    print('Survival percentages:\n', survival_percentages.round(2))
    print('Gender counts:\n', gender_counts)
    print('Survival by gender (%):\n', gender_survival.round(2))
    print('Class counts:\n', class_counts)
    print('Survival by class (%):\n', class_survival.round(2))
    print('Age and fare statistics:\n', df[['Age', 'Fare']].describe())
    return {'survival_counts': survival_counts,
            'survival_percentages': survival_percentages,
            'gender_survival': gender_survival,
            'class_survival': class_survival}
