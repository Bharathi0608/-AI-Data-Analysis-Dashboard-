def generate_report(metrics):
    report = f"""
# Data Analysis Report

## Dataset Overview
- **Total Rows**: {metrics['rows']:,}
- **Total Columns**: {metrics['cols']:,}
- **Numeric Features**: {metrics['numeric_cols']:,}
- **Missing Values**: {metrics['missing_values']:,}

## AI Insights
Use the "Ask AI" feature in the dashboard to generate specific insights about your dataset!
"""
    return report