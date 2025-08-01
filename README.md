# Car Analysis Data Pipeline & Interactive Dashboard

[![Powered by Kedro](https://img.shields.io/badge/powered_by-kedro-ffc900?logo=kedro)](https://kedro.org)

## Project Overview

This project demonstrates a complete, end-to-end data engineering pipeline built with Kedro. It takes a raw dataset of cars from 2025, automatically cleans and processes it, and generates an interactive dashboard for analysis and visualization.

The primary goal is to showcase a maintainable and reproducible data science workflow, from raw data ingestion to final insight delivery.

---

## Features

- **Automated Data Cleaning:** The pipeline automatically handles common data issues like file encoding, mixed data types, special characters in column names, values in ranges (e.g., "70-85 hp"), and missing data.
- **Reproducible Pipeline:** Built with Kedro, the entire workflow is version-controlled, modular, and can be re-run with a single command (`kedro run`).
- **Interactive Dashboard:** Uses `hvPlot` within a Jupyter notebook to create interactive visualizations for exploring relationships between car features like Horsepower, Price, Top Speed, and Manufacturer.
- **Data Summarization:** The pipeline aggregates the cleaned data to provide high-level summaries, such as average price and model count per manufacturer.

---

## Technologies Used

- **Python:** The core programming language.
- **Kedro:** A Python framework for creating reproducible, maintainable, and modular data science code.
- **Pandas:** For high-performance data manipulation and analysis.
- **hvPlot:** A high-level plotting library for creating interactive visualizations.
- **JupyterLab:** For creating and viewing the final dashboard.
- **pyarrow:** The engine used for efficient reading and writing of Parquet files.

---

## How to Run This Project

### 1. Setup

**Clone the repository:**
```bash
git clone <YOUR_REPOSITORY_URL>
cd car-analysis-dashboard
```

**Create and activate a virtual environment:**
```bash
python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

**Install dependencies from the requirements file:**
```bash
pip install -r requirements.txt
```

### 2. Usage

**Place the dataset:**
Download the required dataset and place the `Cars Datasets 2025.csv` file in the `data/01_raw/` directory.

**Run the data pipeline:**
This command executes the entire cleaning and summarization process.
```bash
kedro run
```

**Launch the interactive dashboard:**
This command starts a JupyterLab session where you can open the project's notebook to see the visualizations.
```bash
kedro jupyter lab
```

### Other Useful Commands

**Visualize the pipeline:**
See an interactive diagram of the project's structure.
```bash
kedro viz
```

**Run project tests:**
Kedro sets up a testing framework with `pytest`.
```bash
pytest
```

---

## Data Source

The dataset used for this project contains information about various car models for the year 2025. It was sourced from Kaggle and includes details on specifications, performance, and pricing.