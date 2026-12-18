from src.Data_Load import Data_Ingestion
from dotenv import load_dotenv,dotenv_values
from pathlib import Path
import os
import pandas as pd
ROOT_DIR=Path(__file__).resolve().parent.parent
DATA_DIRECTORY=os.path.join(f"{ROOT_DIR}", 'data')
RAW_DATA_DIRECTORY=os.path.join(f"{DATA_DIRECTORY}", 'raw')
os.makedirs(RAW_DATA_DIRECTORY,exist_ok=True)

di=Data_Ingestion()


paths=dotenv_values(".env")

for keys in paths:
    metadata,data=di.fetch_data(keys)
    
    df,shape,info=di.to_dataframe(data)
    
    data_save_path=di.save_data(df,os.path.join(RAW_DATA_DIRECTORY,f'{keys}_NAVData.csv'))
    print(f'Saved Data:{data_save_path}')
    
    
