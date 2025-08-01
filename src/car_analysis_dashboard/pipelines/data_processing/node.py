import pandas as pd
import numpy as np

def clean_and_preprocess_cars(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans, preprocesses, and standardizes the raw car dataset."""
    # Clean column names first
    df.columns = (df.columns.str.strip().str.replace(r"\(|\)", "", regex=True).str.replace(" ", "_"))
    
    def clean_numeric(series):
        series = series.astype(str).str.lower()
        # Remove commas and common non-numeric characters
        series = series.str.replace(",", "", regex=False)
        series = series.str.replace(r"[a-z/\$%]", "", regex=True)
        # Remove extra whitespace and handle ranges/multiple values
        series = series.str.strip()
        
        def get_mean_from_range(value):
            if pd.isna(value) or value == 'nan' or value == '':
                return np.nan
            
            # Handle ranges like "100-200"
            if '-' in value:
                parts = [p.strip() for p in value.split('-') if p.strip()]
                try:
                    numeric_parts = [float(p) for p in parts if p.replace('.', '').replace(' ', '').isdigit()]
                    return np.mean(numeric_parts) if numeric_parts else np.nan
                except (ValueError, TypeError):
                    return np.nan
            
            # Handle multiple values separated by spaces (take the first one)
            if ' ' in value:
                parts = [p.strip() for p in value.split() if p.strip()]
                if parts:
                    try:
                        # Try to convert the first part
                        return float(parts[0]) if parts[0].replace('.', '').isdigit() else np.nan
                    except (ValueError, TypeError):
                        return np.nan
            
            # Handle single values
            try: 
                return float(value) if value.replace('.', '').isdigit() else np.nan
            except (ValueError, TypeError): 
                return np.nan
        
        return series.apply(get_mean_from_range)
    
    # Find numeric columns dynamically
    numeric_columns = []
    for col in df.columns:
        if any(keyword in col.lower() for keyword in ['horsepower', 'speed', 'performance', 'price', 'seats', 'torque', 'cc', 'battery']):
            numeric_columns.append(col)
    
    # Clean numeric columns
    for col in numeric_columns:
        if col in df.columns:
            df[col] = clean_numeric(df[col])
    
    # Drop rows with missing critical data
    price_cols = [col for col in df.columns if 'price' in col.lower()]
    power_cols = [col for col in df.columns if 'horsepower' in col.lower()]
    
    if price_cols and power_cols:
        df.dropna(subset=price_cols + power_cols, inplace=True)
    
    print("Data cleaning and preprocessing complete.")
    print(f"Cleaned columns: {list(df.columns)}")
    return df

def create_company_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Creates a summary table for each car company."""
    # Find the correct column names dynamically
    company_col = next((col for col in df.columns if 'company' in col.lower()), 'Company_Names')
    price_col = next((col for col in df.columns if 'price' in col.lower()), 'Cars_Prices')
    power_col = next((col for col in df.columns if 'horsepower' in col.lower()), 'HorsePower')
    speed_col = next((col for col in df.columns if 'speed' in col.lower()), 'Total_Speed')
    cars_col = next((col for col in df.columns if 'cars' in col.lower() and 'name' in col.lower()), 'Cars_Names')
    
    summary = df.groupby(company_col).agg(
        average_price=pd.NamedAgg(column=price_col, aggfunc="mean"),
        average_horsepower=pd.NamedAgg(column=power_col, aggfunc="mean"),
        average_top_speed=pd.NamedAgg(column=speed_col, aggfunc="mean"),
        number_of_models=pd.NamedAgg(column=cars_col, aggfunc="count")
    ).reset_index()
    summary = summary.sort_values(by="number_of_models", ascending=False)
    print("Company summary created successfully.")
    return summary