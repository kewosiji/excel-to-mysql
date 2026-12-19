import pandas as pd
from sqlalchemy import create_engine,Engine

def write_data_to_mysql(df:pd.DataFrame,engine:Engine,db_table:str)-> None:
    """
    将DataFrame 写入MYSQL
    if existe+"replace"
    表示如果存在就，先删除旧表在创建新表
    """
    df.to_sql(name=db_table,
              con=engine,
              if_exists="replace",
              index=False,
              chunksize=1000,
              )
