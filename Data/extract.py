import pandas as pd 

def extract_data(filepath):
    df=pd.read_csv(filepath)
if _name_ == "_main_":
     data=extract_data(r"C:\Users\Shashikant Darda\OneDrive\Mutual Funds Analytics\data 2\raw_NAVscheme1.csv")
     print(data.head())
     print(data.shape)
     print(data.dtypes)

     