import pandas as pd
from pathlib import Path
import numpy as np
import requests 
import os
from dotenv import load_dotenv
load_dotenv()

class Data_Ingestion:
    def __init__(self):
        pass
    def fetch_data(self,path):
        '''
        This function fetches the data from an API and returns json

        '''
       


        patho=os.getenv(f'{path}')
        print(f"Fetching data for {path} from {patho}")

        
        
        


        response=requests.get(url=patho)
        data=response.json()
        meta=data['meta']
        data=data['data']



        return meta,data
    def to_dataframe(self,Json):
        '''
        This function  will take file path and convert to a pandas dataframe   it will also print  the shape 
         and info of the dataframe
         '''
        df=pd.DataFrame(Json)

        shape=df.shape
        info=df.info()
        return df,shape,info 
    def save_data(self,data,data_save_path):

        with open(data_save_path,'w') as file:
            data.to_csv(file,index=False)
            return f'Data saved at {data_save_path}'
        
    
    

