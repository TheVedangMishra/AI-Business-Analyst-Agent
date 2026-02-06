import os
from core.llm import get_llm_response
from dotenv import load_dotenv
import sys

# Add parent directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from core.viz_engine import VizEngine

load_dotenv()

class VisualizationAgent:
    def __init__(self):
        # Client is stateless in new implementation
        with open("prompts/visualization_prompt.txt", "r") as f:
            self.system_prompt = f.read()

    def run(self, analysis_results, df):
        data_sample = df.head().to_string()
        
        user_content = f"""
        Analysis Results: {analysis_results}
        Data Sample:
        {data_sample}

        Generate python code to create 1-3 visualizations using Plotly Express (px) or Matplotlib.
        The dataframe is available as 'df'.
        
        For each plot:
        1. Create the figure object.
        2. Assign it to a variable (e.g., fig1, fig2).
        3. Do NOT show the plot (no fig.show()).
        
        At the end of the code, create a list named 'figures' containing all figure objects.
        Example: figures = [fig1, fig2]
        
        Wrap the code in ```python blocks.
        """
        
        content = get_llm_response(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content}
            ]
        )
        code = self._extract_code(content)
        
        generated_plots = []
        if code:
            print("Executing Viz Code...")
            local_vars = {"df": df, "px": __import__("plotly.express"), "plt": __import__("matplotlib.pyplot")}
            try:
                exec(code, {}, local_vars)
                figures = local_vars.get('figures', [])
                
                for i, fig in enumerate(figures):
                    filename = f"plot_{i}.png" # Default, likely overwritten or unused in streamlit
                    # We save it but also return it for streamlit
                    path = VizEngine.save_plot(fig, filename)
                    generated_plots.append(path)
                    
            except Exception as e:
                print(f"Error executing viz code: {e}")
                return str(e)
                
        return generated_plots

    def _extract_code(self, text):
        import re
        match = re.search(r'```python(.*?)```', text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return None
