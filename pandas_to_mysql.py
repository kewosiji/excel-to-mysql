"""
Excel 数据导入 MySQL 项目
功能：读取Excel 文件，使用PANDAS 处理数据，
并写入MySQL数据库。
"""
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine,Engine
from urllib.parse import quote_plus
#===============get env==================
def load_config():
    """
    读取.env 文件中的配置
    返还一个配置字典
    """
    base_dir = Path(__file__).resolve().parent
    env_path= base_dir /".env"
    load_dotenv(env_path)
    config={"file_result":os.getenv("FILE_RESULT"),
            "db_user":os.getenv("DB_USER"),
            "db_password":os.getenv("DB_PASSWORD"),
            "db_host":os.getenv("DB_HOST"),
            "db_port":os.getenv("DB_PORT","3306"),
            "db_name":os.getenv("DB_NAME"),
            "db_table":os.getenv("DB_TABLE"),
            }
    return config,base_dir
#==============检查配置文件是否存在===============
def validate_config(config):
    """
    检查必要配置是否存在
    如果缺少配置，直接抛出错误并提示
    """
    required_keys=[
                   "file_result",
                   "db_user",
                   "db_password",
                   "db_host",
                   "db_port",
                   "db_name",
                   "db_table",
               
                ]
    missing_keys=[
        key for key in required_keys
        if not config.get(key)
    ]
    if missing_keys:
        raise ValueError(
            f"缺少必要的配置:{','.join(missing_keys)}。"
            f"请检查.env文件"
        )
#==============读取Excel文件===============
def read_excel_file(file_path:Path) -> pd.DataFrame:
    """
    读取Excel文件
    参数：
    file_path: 文件路径
    返回：
    DataFrame: 读取的Excel文件内容
    """
    if not file_path.exists():
        raise FileNotFoundError(f"找不到Excel文件:{file_path}")
    df=pd.read_excel(file_path)
    if df.empty:
        raise ValueError("Excel文件为空")
    return df
#==============创建数据库连接===============
def create_mysql_engine(config:dict) -> Engine:
    """
    创建数据库连接
    参数：
    config: 配置字典
    返回：
    Engine: 数据库连接引擎
    """
    password=quote_plus(config["db_password"])
    database_url=(f"mysql+pymysql://{config['db_user']}:{password}"
                  f"@{config['db_host']}:{config['db_port']}/{config['db_name']}"
                  f"?charset=utf8mb4"
                  )
    engine=create_engine(database_url)
    return engine
#==============写入数据库===============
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
#==============主函数===============
def main():
    """
    主程序入口
    """
    print("开始执行Excel 导入MYSQL程序")
    try:
        config,base_dir=load_config()
        validate_config(config)
        file_path=base_dir/config["file_result"]
        df=read_excel_file(file_path)
        print(f"开始读取Excel 文件,共{len(df)}行数据")
        print(f"Excel列名：{list(df.columns)}")
        engine=create_mysql_engine(config)
        write_data_to_mysql(df,engine,config["db_table"])
        print(f"导入成功：{len(df)}条数据已写入表{config['db_table']}")
    except Exception as e:
        print(f"导入失败：{e}")
        raise
#==============运行主函数===============
if __name__=="__main__":
    main()




