import os
from core.llm import get_llm_response
from dotenv import load_dotenv

load_dotenv()

class RecommendationAgent:
    def __init__(self):
        # Client is stateless in new implementation
        with open("prompts/recommendation_prompt.txt", "r") as f:
            self.system_prompt = f.read()

    def run(self, business_insights, analysis_results):
        user_content = f"Business Insights: {business_insights}\n\nAnalysis Results: {analysis_results}"
        
        response = get_llm_response(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content}
            ]
        )
        return response
