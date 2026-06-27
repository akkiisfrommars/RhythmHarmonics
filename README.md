# BioRhythm Harmonics Analyzer

This Python project analyzes your physiological data to uncover potential harmonic correlations with environmental circadian rhythms. It offers personalized, gentle suggestions for subtle lifestyle adjustments to better align with natural cycles.

## Features

*   Upload and parse diverse physiological data (e.g., sleep patterns, activity logs).
*   Cross-reference data with local astronomical and meteorological circadian data.
*   Visualize potential correlations and deviations in an intuitive graph.
*   Generate personalized, non-medical 'gentle nudge' recommendations.

## Setup

Install the necessary dependencies using pip:

```bash
pip install -r requirements.txt
```

## Usage

To run the analyzer, execute the `main.py` script. You can optionally create sample data, specify date ranges, and generate plots.

Example:

```bash
python main.py --create-sample-sleep --create-sample-activity --plot --start-date 2023-10-01 --end-date 2023-10-07
```

## License

This project is MIT licensed.
