import os
from core.llm import get_llm_response
from dotenv import load_dotenv

load_dotenv()

class InsightAgent:
    def __init__(self):
        # Client is stateless in new implementation
        with open("prompts/insight_generator_prompt.txt", "r") as f:
            self.system_prompt = f.read()

    def run(self, kpi_results, analysis_findings):
        user_content = f"KPI Results: {kpi_results}\n\nAnalysis Findings: {analysis_findings}"
        
        response = get_llm_response(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content}
            ]
        )
        return response
