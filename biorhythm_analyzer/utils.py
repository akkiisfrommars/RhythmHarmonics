import matplotlib.pyplot as plt
import pandas as pd

def plot_data_correlation(df, physiological_col, environmental_col, title="Physiological vs. Environmental Correlation"):
    """Visualizes potential correlations between two data columns."""
    if df.empty or physiological_col not in df.columns or environmental_col not in df.columns:
        print("Error: DataFrame is empty or required columns are missing for plotting.")
        return

    plt.figure(figsize=(12, 6))

    # Plot physiological data
    plt.subplot(2, 1, 1)
    plt.plot(df['timestamp'], df[physiological_col], label=physiological_col.replace('_', ' ').title())
    plt.ylabel(physiological_col.replace('_', ' ').title())
    plt.title(title)
    plt.grid(True)
    plt.legend()

    # Plot environmental data
    plt.subplot(2, 1, 2)
    plt.plot(df['timestamp'], df[environmental_col], label=environmental_col.replace('_', ' ').title(), color='orange')
    plt.ylabel(environmental_col.replace('_', ' ').title())
    plt.xlabel("Timestamp")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.show()

def create_sample_sleep_data(num_days=7):
    """Creates a sample CSV file for sleep data."""
    end_time = datetime.now()
    start_time = end_time - timedelta(days=num_days)
    date_range = pd.date_range(start=start_time, end=end_time, freq='D')
    
    data = []
    for date in date_range:
        sleep_start = date.replace(hour=23, minute=0, second=0) + timedelta(days=np.random.randint(-1, 1))
        sleep_end = sleep_start + timedelta(hours=np.random.randint(6, 9), minutes=np.random.randint(0, 59))
        data.append({'start_time': sleep_start, 'end_time': sleep_end})
        
    df = pd.DataFrame(data)
    df.to_csv('sample_sleep_data.csv', index=False)
    print("Created sample_sleep_data.csv")

def create_sample_activity_data(num_days=7):
    """Creates a sample CSV file for activity data."""
    end_time = datetime.now()
    start_time = end_time - timedelta(days=num_days)
    date_range = pd.date_range(start=start_time, end=end_time, freq='H')
    
    data = []
    for ts in date_range:
        activity_level = np.random.randint(0, 100)
        data.append({'timestamp': ts, 'activity_level': activity_level})
        
    df = pd.DataFrame(data)
    df.to_csv('sample_activity_data.csv', index=False)
    print("Created sample_activity_data.csv")
