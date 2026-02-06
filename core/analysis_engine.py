import pandas as pd

class AnalysisEngine:
    @staticmethod
    def execute_analysis(df, code):
        """
        Executes the provided Python code on the dataframe.
        WARNING: This is a security risk if code is not sanitized. 
        For a local agent, we assume trust.
        """
        local_vars = {"df": df, "pd": pd}
        try:
            exec(code, {}, local_vars)
            return local_vars.get('result', "No result variable found.")
        except Exception as e:
            return str(e)
