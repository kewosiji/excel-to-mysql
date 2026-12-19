from sqlalchemy import create_engine,Engine
from urllib.parse import quote_plus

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