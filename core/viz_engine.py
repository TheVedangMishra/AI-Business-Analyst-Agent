import matplotlib.pyplot as plt
import plotly.express as px
import os

class VizEngine:
    @staticmethod
    def save_plot(fig, filename, output_dir="outputs/charts"):
        """Saves a matplotlib or plotly figure."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        path = os.path.join(output_dir, filename)
        
        try:
            # Check if it's a plotly figure
            if hasattr(fig, 'write_image'):
                fig.write_image(path)
            # Check if it's a matplotlib figure
            elif hasattr(fig, 'savefig'):
                fig.savefig(path)
            else:
                print("Unsupported figure type.")
        except Exception as e:
            print(f"Error saving plot: {e}")
        return path
