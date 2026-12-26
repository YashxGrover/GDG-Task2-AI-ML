import matplotlib.pyplot as plt
import seaborn as sns
from .part05_visualize import save_plot


def run(df, output_dir, show=False):
    # Exclude identifiers and select meaningful numerical features
    columns = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare', 'HasCabin']
    matrix = df[columns].corr()
    print(matrix.round(2))

    plt.figure(figsize=(10, 7))
    sns.heatmap(matrix, annot=True, cmap='coolwarm', fmt='.2f',
                linewidths=0.5, vmin=-1, vmax=1)
    plt.title('Correlation Heatmap of Titanic Dataset')
    save_plot(output_dir, '06_correlation_heatmap.png', show)
    return matrix
