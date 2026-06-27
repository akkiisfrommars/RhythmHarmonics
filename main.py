import argparse
from biorhythm_analyzer.core import BioRhythmAnalyzer
from biorhythm_analyzer.utils import plot_data_correlation, create_sample_sleep_data, create_sample_activity_data

def main():
    parser = argparse.ArgumentParser(description="BioRhythm Harmonics Analyzer")
    parser.add_argument("--create-sample-sleep", action="store_true", help="Create a sample sleep data CSV.")
    parser.add_argument("--create-sample-activity", action="store_true", help="Create a sample activity data CSV.")
    parser.add_argument("--sleep-file", type=str, default="sample_sleep_data.csv", help="Path to the sleep data CSV file.")
    parser.add_argument("--activity-file", type=str, default="sample_activity_data.csv", help="Path to the activity data CSV file.")
    parser.add_argument("--latitude", type=float, default=34.0522, help="Latitude for environmental data.")
    parser.add_argument("--longitude", type=float, default=-118.2437, help="Longitude for environmental data.")
    parser.add_argument("--start-date", type=str, default="2023-01-01", help="Start date for environmental data (YYYY-MM-DD).")
    parser.add_argument("--end-date", type=str, default="2023-01-07", help="End date for environmental data (YYYY-MM-DD).")
    parser.add_argument("--plot", action="store_true", help="Visualize correlations.")

    args = parser.parse_args()

    if args.create_sample_sleep:
        create_sample_sleep_data()
    if args.create_sample_activity:
        create_sample_activity_data()

    analyzer = BioRhythmAnalyzer()

    # Load physiological data
    try:
        analyzer.load_physiological_data(args.sleep_file, data_type='sleep')
        print(f"Loaded sleep data from {args.sleep_file}")
    except Exception as e:
        print(f"Could not load sleep data: {e}. Ensure the file exists or use --create-sample-sleep.")

    try:
        analyzer.load_physiological_data(args.activity_file, data_type='activity')
        print(f"Loaded activity data from {args.activity_file}")
    except Exception as e:
        print(f"Could not load activity data: {e}. Ensure the file exists or use --create-sample-activity.")

    # Generate environmental data
    try:
        analyzer.generate_environmental_data(args.start_date, args.end_date, args.latitude, args.longitude)
        print(f"Generated environmental data for {args.start_date} to {args.end_date}")
    except Exception as e:
        print(f"Could not generate environmental data: {e}")

    # Analyze correlations
    analysis_results = analyzer.analyze_correlations()

    # Generate recommendations
    recommendations = analyzer.get_recommendations(analysis_results)
    if recommendations:
        print("\n--- Gentle Nudge Recommendations ---")
        for i, rec in enumerate(recommendations):
            print(f"{i+1}. {rec}")
        print("----------------------------------")
    else:
        print("\nNo specific recommendations generated at this time.")

    # Visualize data if requested
    if args.plot and not analysis_results.empty:
        print("\nGenerating plot...")
        # Ensure physiological_data is loaded and has 'timestamp' for plotting
        if not analyzer.physiological_data.empty and 'timestamp' in analyzer.physiological_data.columns:
            # We need to merge physiological data with environmental data for plotting
            # For simplicity, let's assume sleep data is the primary focus for plotting
            # and it has 'duration' and we can correlate it with 'daylight_hours'
            if 'duration' in analyzer.physiological_data.columns and 'daylight_hours' in analysis_results.columns:
                 plot_data_correlation(analysis_results, 'duration', 'daylight_hours', title='Sleep Duration vs. Daylight Hours')
            else:
                print("Skipping plot: Missing 'duration' in physiological data or 'daylight_hours' in analysis results.")
        else:
            print("Skipping plot: Physiological data not loaded or missing 'timestamp' column.")

if __name__ == "__main__":
    main()
