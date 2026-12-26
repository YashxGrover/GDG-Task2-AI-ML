import argparse
from pathlib import Path

import part01_load
import part02_inspect
import part03_clean
import part04_stats
import part05_visualize
import part06_correlation
import part07_observations


def main(source=part01_load.DATA_URL, output_dir=Path('outputs'), show=False):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Run the seven parts in sequence, passing data between them
    print('\nPart 1 — Dataset loading and exploration')
    original_df = part01_load.run(source)
    print('\nPart 2 — Missing values and duplicates')
    part02_inspect.run(original_df, output_dir, show)
    print('\nPart 3 — Data cleaning')
    df = part03_clean.run(original_df)
    print('\nPart 4 — Basic statistics')
    stats = part04_stats.run(df)
    print('\nPart 5 — Visualizations')
    part05_visualize.run(df, stats, output_dir, show)
    print('\nPart 6 — Correlation heatmap')
    matrix = part06_correlation.run(df, output_dir, show)
    print('\nPart 7 — Observations')
    part07_observations.run(df, stats, matrix, output_dir)
    print(f'\nAnalysis completed. Results: {output_dir.resolve()}')
    return df


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Titanic exploratory data analysis')
    parser.add_argument('--csv', default=part01_load.DATA_URL, help='Local CSV path or URL')
    parser.add_argument('--output', default='outputs', help='Output directory')
    parser.add_argument('--show', action='store_true', help='Display graphs interactively')
    args = parser.parse_args()
    main(args.csv, args.output, args.show)
