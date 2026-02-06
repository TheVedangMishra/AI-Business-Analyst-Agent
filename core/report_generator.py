import os

class ReportGenerator:
    @staticmethod
    def generate_report(data, output_dir="outputs/reports", filename="report.md"):
        """Generates a markdown report."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        path = os.path.join(output_dir, filename)
        
        report_content = f"""# AI Business Analyst Report

## Business Objective
{data.get('business_objective', 'N/A')}

## Analysis Plan
{data.get('analysis_plan', 'N/A')}

## Analysis Results
{data.get('analysis_results', 'N/A')}

## Data Visualizations
{data.get('viz_plan', 'N/A')}

## Key Insights
{data.get('insights', 'N/A')}

## Recommendations
{data.get('recommendations', 'N/A')}
"""
        with open(path, "w") as f:
            f.write(report_content)
        
        return path
