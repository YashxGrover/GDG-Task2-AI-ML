import pandas as pd

DATA_URL = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'


def run(source=DATA_URL):
    # Load and inspect the original dataset
    df = pd.read_csv(source)
    print(df.head(), df.tail(), sep='\n\n')
    print('Dataset shape:', df.shape)
    print('Columns:', df.columns.tolist())
    df.info()
    print(df.describe())
    print(df.describe(include='object'))
    return df
