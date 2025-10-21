import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Quick data visualization demo with Plotly
# Install: pip install plotly pandas numpy

def create_sample_data():
    """Generate sample sales data"""
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=100)
    sales = np.random.randint(100, 1000, 100)
    regions = np.random.choice(['North', 'South', 'East', 'West'], 100)
    
    df = pd.DataFrame({
        'date': dates,
        'sales': sales,
        'region': regions,
        'profit': sales * np.random.uniform(0.1, 0.3, 100)
    })
    
    return df

def create_visualizations():
    """Create multiple visualizations"""
    print('Data Visualization Demo - Ready in under 2 mins!')
    
    df = create_sample_data()
    
    # 1. Line chart - Sales over time
    fig1 = px.line(df, x='date', y='sales', 
                   title='Sales Over Time',
                   labels={'sales': 'Sales ($)', 'date': 'Date'})
    fig1.write_html('sales_timeline.html')
    print('Created: sales_timeline.html')
    
    # 2. Bar chart - Sales by region
    region_sales = df.groupby('region')['sales'].sum().reset_index()
    fig2 = px.bar(region_sales, x='region', y='sales',
                  title='Total Sales by Region',
                  labels={'sales': 'Total Sales ($)', 'region': 'Region'},
                  color='region')
    fig2.write_html('sales_by_region.html')
    print('Created: sales_by_region.html')
    
    # 3. Scatter plot - Sales vs Profit
    fig3 = px.scatter(df, x='sales', y='profit', color='region',
                      title='Sales vs Profit by Region',
                      labels={'sales': 'Sales ($)', 'profit': 'Profit ($)'})
    fig3.write_html('sales_vs_profit.html')
    print('Created: sales_vs_profit.html')
    
    print('\nAll visualizations created! Open the HTML files to view.')

if __name__ == '__main__':
    create_visualizations()
