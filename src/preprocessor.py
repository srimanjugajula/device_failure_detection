import pandas as pd

def preprocess_data(df):
    """
    Cleans and preprocesses device failure data, including feature engineering.
    """
    # 1. Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # 2. Extract basic time features
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek

    # 3. Create 'dtcat' categorical feature
    def get_dtcat(row):
        hour = row['hour']
        day = row['day_of_week']
        if day < 5:  # Weekday
            if 7 <= hour < 19:
                return 'Weekday Day'
            else:
                return 'Weekday Night'
        else:  # Weekend
            if 7 <= hour < 19:
                return 'Weekend Day'
            else:
                return 'Weekend Night'

    df['dtcat'] = df.apply(get_dtcat, axis=1)

    return df
