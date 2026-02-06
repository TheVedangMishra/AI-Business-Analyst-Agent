import os
from core.llm import get_llm_response
from dotenv import load_dotenv

load_dotenv()

class BusinessUnderstandingAgent:
    def __init__(self):
        # Client is stateless in new implementation
        with open("prompts/business_understanding_prompt.txt", "r") as f:
            self.system_prompt = f.read()

    def run(self, business_problem, schema):
        user_content = f"Business Problem: {business_problem}\n\nDataset Schema: {schema}"
        
        response = get_llm_response(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content}
            ]
        )
        return response
