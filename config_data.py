from dotenv import load_dotenv
import os
from pathlib import Path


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