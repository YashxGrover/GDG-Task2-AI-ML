import matplotlib.pyplot as plt
import seaborn as sns


def save_plot(output_dir, filename, show):
    plt.tight_layout()
    plt.savefig(output_dir / filename, dpi=150)
    if show:
        plt.show()
    plt.close()


def run(df, stats, output_dir, show=False):
    # Survival counts with Matplotlib
    plt.figure(figsize=(7, 5))
    plt.bar(['Did not survive', 'Survived'], stats['survival_counts'],
            color=['#64748b', '#0f766e'])
    plt.title('Titanic Passenger Survival Distribution')
    plt.ylabel('Number of Passengers')
    save_plot(output_dir, '01_survival_counts.png', show)

    # Survival rates by gender
    plt.figure(figsize=(7, 5))
    sns.barplot(data=df, x='Sex', y='Survived')
    plt.title('Survival Rate by Gender')
    plt.xlabel('Gender')
    plt.ylabel('Survival Rate')
    save_plot(output_dir, '02_survival_by_gender.png', show)

    # Distribution of passenger ages
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='Age', bins=30, kde=True)
    plt.title('Distribution of Passenger Ages')
    plt.xlabel('Age')
    plt.ylabel('Number of Passengers')
    save_plot(output_dir, '03_age_distribution.png', show)

    # Fare distribution by passenger class
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='Pclass', y='Fare')
    plt.title('Ticket Fare Distribution by Passenger Class')
    plt.xlabel('Passenger Class')
    plt.ylabel('Fare')
    save_plot(output_dir, '04_fare_by_class.png', show)

    # Relationship between passenger age and fare
    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x='Age', y='Fare', hue='Survived', alpha=0.7)
    plt.title('Passenger Age vs Ticket Fare')
    plt.xlabel('Age')
    plt.ylabel('Fare')
    save_plot(output_dir, '05_age_vs_fare.png', show)
