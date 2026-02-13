def split_features_target(df):
    X = df.drop("pass", axis=1)
    y = df["pass"]
    return X, y
