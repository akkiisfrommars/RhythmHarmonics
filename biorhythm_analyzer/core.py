import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class BioRhythmAnalyzer:
    def __init__(self, timezone='UTC'):
        self.timezone = timezone
        self.physiological_data = pd.DataFrame()
        self.environmental_data = pd.DataFrame()

    def load_physiological_data(self, data, data_type='sleep'):
        """Loads and parses physiological data."""
        if isinstance(data, str):
            # Assume CSV for now
            try:
                df = pd.read_csv(data)
            except FileNotFoundError:
                print(f"Error: File not found at {data}")
                return
            except Exception as e:
                print(f"Error reading CSV: {e}")
                return
        elif isinstance(data, pd.DataFrame):
            df = data
        else:
            print("Error: Unsupported data format. Please provide a file path or DataFrame.")
            return

        # Basic parsing and standardization
        if data_type == 'sleep':
            if 'start_time' in df.columns and 'end_time' in df.columns:
                df['start_time'] = pd.to_datetime(df['start_time'])
                df['end_time'] = pd.to_datetime(df['end_time'])
                df['duration'] = df['end_time'] - df['start_time']
                self.physiological_data = df
            else:
                print("Error: Sleep data must contain 'start_time' and 'end_time' columns.")
        elif data_type == 'activity':
            if 'timestamp' in df.columns and 'activity_level' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                self.physiological_data = df
            else:
                print("Error: Activity data must contain 'timestamp' and 'activity_level' columns.")
        else:
            print(f"Unsupported data_type: {data_type}")

    def generate_environmental_data(self, start_date, end_date, latitude, longitude):
        """Generates simulated environmental circadian data."""
        date_range = pd.date_range(start=start_date, end=end_date, freq='H')
        df = pd.DataFrame({'timestamp': date_range})

        # Simulate sunrise/sunset and day length based on latitude and date
        # This is a simplified model. For real-world, use a dedicated library.
        day_of_year = df['timestamp'].dt.dayofyear
        hours_in_day = 24
        declination = 23.45 * np.sin(np.radians(360/365 * (day_of_year - 81)))
        hour_angle_max = np.degrees(np.arccos(np.cos(np.radians(90.83)) / (np.cos(np.radians(latitude)) * np.cos(np.radians(declination))) - np.tan(np.radians(latitude)) * np.tan(np.radians(declination))))

        sunrise = 12 - hour_angle_max / 15
        sunset = 12 + hour_angle_max / 15

        df['sunrise'] = df['timestamp'].dt.hour.apply(lambda h: h if h < sunrise.iloc[0] else np.nan)
        df['sunset'] = df['timestamp'].dt.hour.apply(lambda h: h if h > sunset.iloc[0] else np.nan)
        df['daylight_hours'] = hour_angle_max / 15

        # Simulate temperature fluctuations (simplified)
        avg_temp = 15 + 10 * np.sin(2 * np.pi * (day_of_year - 100) / 365)
        temp_variation = 5 * np.sin(2 * np.pi * (df['timestamp'].dt.hour - 12) / 24)
        df['temperature'] = avg_temp + temp_variation + np.random.randn(len(df)) * 2

        self.environmental_data = df

    def analyze_correlations(self):
        """Analyzes correlations between physiological and environmental data."""
        if self.physiological_data.empty or self.environmental_data.empty:
            print("Error: Load both physiological and environmental data before analyzing.")
            return pd.DataFrame()

        # Merge dataframes on timestamp (or closest timestamp)
        # For simplicity, we'll resample physiological data to hourly if needed
        # and then merge.
        merged_df = pd.merge_asof(self.physiological_data.sort_values('timestamp'),
                                 self.environmental_data.sort_values('timestamp'),
                                 on='timestamp', direction='nearest')

        # Example correlation: Sleep duration vs. daylight hours
        if 'duration' in self.physiological_data.columns and 'daylight_hours' in merged_df.columns:
            correlation = merged_df['duration'].corr(merged_df['daylight_hours'])
            print(f"Correlation between sleep duration and daylight hours: {correlation:.2f}")
            return merged_df # Return merged for further analysis/visualization
        else:
            print("Could not perform sleep duration vs. daylight correlation. Missing columns.")
            return merged_df

    def get_recommendations(self, analysis_results):
        """Generates personalized 'gentle nudge' recommendations."""
        recommendations = []
        if analysis_results.empty:
            return recommendations

        # Example recommendation logic
        avg_sleep_duration = analysis_results['duration'].mean()
        avg_daylight = analysis_results['daylight_hours'].mean()

        if avg_sleep_duration < timedelta(hours=7):
            recommendations.append("Consider winding down earlier in the evening to support consistent sleep.")
        if avg_daylight < 10 and avg_sleep_duration < timedelta(hours=7.5):
            recommendations.append("Maximizing exposure to natural light during the day might help regulate your sleep cycle.")

        # Add more complex logic based on other correlations or deviations

        return recommendations
