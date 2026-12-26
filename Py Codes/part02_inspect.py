import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def run(df, output_dir, show=False):
    # Identify missing values and exact duplicates
    missing = df.isnull().sum()
    report = pd.DataFrame({'Missing Values': missing,
                           'Missing Percentage': missing / len(df) * 100})
    print(report.sort_values('Missing Values', ascending=False).round(2))
    print('Duplicate rows:', df.duplicated().sum())

    plt.figure(figsize=(10, 5))
    sns.heatmap(df.isnull(), cbar=False, yticklabels=False)
    plt.title('Missing Values in Titanic Dataset')
    plt.xlabel('Columns')
    plt.ylabel('Passengers')
    plt.tight_layout()
    plt.savefig(output_dir / '00_missing_values.png', dpi=150)
    if show:
        plt.show()
    plt.close()
    return report
