#test data_ingestion

import sys
import os

# Add the project root and src directory to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src_path = os.path.join(project_root, 'src')
sys.path.append(project_root)
sys.path.append(src_path)

from components.data_ingestion import DataIngestion

if __name__ == "__main__":
    ingestion = DataIngestion()
    output_path = ingestion.initiate_data_ingestion()
    print(f"Data saved to: {output_path}")