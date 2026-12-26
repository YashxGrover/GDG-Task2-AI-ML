def run(original_df):
    # Keep the original data unchanged
    df = original_df.drop_duplicates().copy()

    # Fill missing ages using group medians with an overall fallback
    age_medians = df.groupby(['Pclass', 'Sex'])['Age'].median()
    print('Group medians:\n', age_medians)
    df['Age'] = df['Age'].fillna(
        df.groupby(['Pclass', 'Sex'])['Age'].transform('median')
    )
    df['Age'] = df['Age'].fillna(df['Age'].median())

    # Fill missing embarkation categories
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

    # Preserve whether cabin information was recorded
    df['HasCabin'] = df['Cabin'].notna().astype(int)
    df = df.drop(columns=['Cabin'])

    # Verify the cleaned dataset
    print('Missing Fare values:', df['Fare'].isnull().sum())
    print('Missing values after cleaning:\n', df.isnull().sum())
    print('Duplicate rows:', df.duplicated().sum())
    print('Original shape:', original_df.shape)
    print('Cleaned shape:', df.shape)
    print('Cabin availability:\n', df['HasCabin'].value_counts())
    return df
