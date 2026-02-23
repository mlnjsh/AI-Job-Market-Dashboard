import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

def generate_synthetic_data():
    np.random.seed(42)
    n_records = 2000
    
    # Dates
    dates = pd.to_datetime(np.random.choice(pd.date_range('2020-01-01', '2025-12-31', freq='D'), n_records))
    
    # Roles
    roles = ['Machine Learning Engineer', 'Data Scientist', 'AI Research Scientist', 
             'Deep Learning Engineer', 'Computer Vision Engineer', 'NLP Engineer', 
             'AI Product Manager', 'AI Ethicist', 'Generative AI Developer', 'Agentic AI Architect']
    probs = [0.25, 0.20, 0.10, 0.12, 0.08, 0.08, 0.07, 0.03, 0.04, 0.03]
    assigned_roles = np.random.choice(roles, n_records, p=probs)
    
    # Experience Levels
    exp_levels = ['Entry', 'Mid', 'Senior', 'Executive']
    exp_probs = [0.2, 0.4, 0.3, 0.1]
    assigned_exp = np.random.choice(exp_levels, n_records, p=exp_probs)
    exp_mult = {'Entry': 1.0, 'Mid': 1.4, 'Senior': 2.2, 'Executive': 3.5}
    
    # Locations
    locations = ['San Francisco Bay Area', 'Seattle', 'New York', 'London', 'Austin', 'Toronto', 'Remote', 'Emerging Hub']
    loc_probs = [0.2, 0.15, 0.15, 0.1, 0.1, 0.05, 0.2, 0.05]
    assigned_locs = np.random.choice(locations, n_records, p=loc_probs)
    loc_mult = {'San Francisco Bay Area': 1.6, 'Seattle': 1.5, 'New York': 1.5, 'London': 1.3, 
                'Austin': 1.2, 'Toronto': 1.1, 'Remote': 1.0, 'Emerging Hub': 0.9}
    
    # Base Salary calculation
    base_salaries = []
    for r, e, l, d in zip(assigned_roles, assigned_exp, assigned_locs, dates):
        # Base anchor
        anchor = 100000 
        if r in ['Generative AI Developer', 'Agentic AI Architect', 'AI Research Scientist']:
            anchor += 30000
            
        # Growth over time (approx 8% annual)
        years_passed = (d.year - 2020) + (d.month / 12.0)
        time_mult = 1.08 ** years_passed
        
        salary = anchor * exp_mult[e] * loc_mult[l] * time_mult
        
        # Add lognormal noise
        salary = salary * np.random.lognormal(mean=0, sigma=0.1)
        base_salaries.append(round(salary, -3)) # Round to nearest thousand

    df = pd.DataFrame({
        'Date': dates,
        'Role': assigned_roles,
        'Experience': assigned_exp,
        'Location': assigned_locs,
        'Base_Salary': base_salaries
    })
    
    return df

def create_dashboard(df):
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            'Role Distribution (Count)', 
            'Compensation by Role', 
            'Salary by Experience Level', 
            'Timeline of Postings'
        )
    )

    # 1. Role Distribution
    role_counts = df['Role'].value_counts().reset_index()
    role_counts.columns = ['Role', 'Count']
    fig.add_trace(go.Bar(x=role_counts['Count'], y=role_counts['Role'], orientation='h', name='Roles'),
                  row=1, col=1)

    # 2. Compensation by Role
    fig.add_trace(go.Box(x=df['Role'], y=df['Base_Salary'], name='Salary Dist'),
                  row=1, col=2)

    # 3. Salary By Exp
    exp_order = ['Entry', 'Mid', 'Senior', 'Executive']
    fig.add_trace(go.Box(x=df['Experience'], y=df['Base_Salary'], name='Exp level'),
                  row=2, col=1)

    # 4. Timeline
    df_time = df.set_index('Date').resample('ME').size().reset_index(name='Postings')
    fig.add_trace(go.Scatter(x=df_time['Date'], y=df_time['Postings'], mode='lines+markers', name='Trend'),
                  row=2, col=2)

    fig.update_layout(height=800, width=1200, title_text="AI Job Market Intelligence Dashboard", showlegend=False)
    
    # Save the files
    os.makedirs('data/synthetic', exist_ok=True)
    df.to_csv('data/synthetic/ai_job_market_synthetic.csv', index=False)
    
    os.makedirs('dashboard/static_exports', exist_ok=True)
    fig.write_html("dashboard/static_exports/ai_dashboard.html", include_plotlyjs='cdn', full_html=True)
    print("Successfully generated data and dashboard!")

if __name__ == "__main__":
    df = generate_synthetic_data()
    create_dashboard(df)
