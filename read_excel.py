import pandas as pd
from pathlib import Path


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