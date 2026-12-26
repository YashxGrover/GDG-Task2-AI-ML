def run(df, stats, matrix, output_dir):
    # Derive observations from calculated results rather than hard-coded numbers
    overall = stats['survival_percentages'][1]
    counts = stats['survival_counts']
    gender = stats['gender_survival']
    classes = stats['class_survival']
    findings = [
        f'1. Overall survival: {counts[1]} of {len(df)} passengers ({overall:.2f}%) survived.',
        '2. Survival by gender: ' + ', '.join(f'{g}: {r:.2f}%' for g, r in gender.items()) + '.',
        '3. Survival by class: ' + ', '.join(f'class {c}: {r:.2f}%' for c, r in classes.items()) + '.',
        f'4. Age: cleaned mean {df["Age"].mean():.2f}, median {df["Age"].median():.2f}; correlation with survival {matrix.loc["Age", "Survived"]:.2f}. Imputed ages limit interpretation.',
        f'5. Fare: mean {df["Fare"].mean():.2f}, median {df["Fare"].median():.2f}, maximum {df["Fare"].max():.2f}; correlation with class {matrix.loc["Fare", "Pclass"]:.2f}. Class 1 is the highest class.'
    ]
    report = '\n\n'.join(findings) + '\n\nCorrelation does not establish causation. HasCabin indicates recorded information, not actual cabin ownership.\n'
    print(report)
    (output_dir / 'observations.txt').write_text(report, encoding='utf-8')
    return findings
