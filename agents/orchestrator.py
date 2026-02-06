from .business_understanding_agent import BusinessUnderstandingAgent
from .analysis_planner_agent import AnalysisPlannerAgent
from .data_analyst_agent import DataAnalystAgent
from .visualization_agent import VisualizationAgent
from .insight_agent import InsightAgent
from .recommendation_agent import RecommendationAgent
import pandas as pd

class Orchestrator:
    def __init__(self):
        self.business_agent = BusinessUnderstandingAgent()
        self.planner_agent = AnalysisPlannerAgent()
        self.data_agent = DataAnalystAgent()
        self.viz_agent = VisualizationAgent()
        self.insight_agent = InsightAgent()
        self.recommendation_agent = RecommendationAgent()

    def run(self, business_problem, data_path_or_df):
        # 1. Load Data
        if isinstance(data_path_or_df, str):
            df = pd.read_csv(data_path_or_df)
        else:
            df = data_path_or_df # Assume it's a dataframe if not string
            
        schema = str(df.dtypes)
        # data_sample = df.head().to_string() # No longer needed here as agents handle it

        print("--- Business Understanding ---")
        business_objective = self.business_agent.run(business_problem, schema)
        print(business_objective)

        print("\n--- Analysis Planning ---")
        analysis_plan = self.planner_agent.run(business_objective, schema)
        print(analysis_plan)

        print("\n--- Data Analysis ---")
        # PASS THE FULL DATAFRAME
        analysis_results = self.data_agent.run(analysis_plan, df, schema)
        print(analysis_results)

        print("\n--- Visualization Planning ---")
        # PASS THE FULL DATAFRAME and results
        viz_paths = self.viz_agent.run(analysis_results, df)
        print(viz_paths)

        print("\n--- Insight Generation ---")
        insights = self.insight_agent.run(analysis_results, analysis_results)
        print(insights)

        print("\n--- Recommendations ---")
        recommendations = self.recommendation_agent.run(insights, analysis_results)
        print(recommendations)

        return {
            "business_objective": business_objective,
            "analysis_plan": analysis_plan,
            "analysis_results": analysis_results,
            "viz_paths": viz_paths, # Changed from viz_plan
            "insights": insights,
            "recommendations": recommendations
        }
