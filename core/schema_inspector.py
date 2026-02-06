import pandas as pd

class SchemaInspector:
    @staticmethod
    def get_schema(df):
        """Returns the schema of the dataframe as a string."""
        return str(df.dtypes)

    @staticmethod
    def get_summary(df):
        """Returns basic summary statistics."""
        return df.describe(include='all').to_string()
