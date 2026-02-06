import os
from core.llm import get_llm_response
from dotenv import load_dotenv
import pandas as pd
import sys

# Add parent directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.analysis_engine import AnalysisEngine

load_dotenv()

class DataAnalystAgent:
    def __init__(self):
        # Client is stateless in new implementation
        with open("prompts/data_analyst_prompt.txt", "r") as f:
            self.system_prompt = f.read()

    def run(self, analysis_plan, df, schema):
        # We send a sample to the LLM
        data_sample = df.head().to_string()
        
        user_content = f"""
        Analysis Plan: {analysis_plan}
        Dataset Schema: {schema}
        Data Sample:
        {data_sample}

        generate python code to perform the analysis plan. 
        The code should be a valid python script that can be executed.
        The dataframe is available as 'df'.
        Store the final result of your analysis in a variable named 'result'.
        'result' should be a string or a dictionary summarizing the findings.
        Do not use print().
        Wrap the code in ```python blocks.
        """
        
        content = get_llm_response(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content}
            ]
        )
        
        # Extract code
        code = self._extract_code(content)
        
        if code:
            print("Executing Analysis Code...")
            # Execute code on the REAL dataframe
            execution_result = AnalysisEngine.execute_analysis(df, code)
            return f"Analysis Output:\n{execution_result}\n\nLLM Explanation:\n{content}"
        else:
            return content

    def _extract_code(self, text):
        import re
        match = re.search(r'```python(.*?)```', text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return None
