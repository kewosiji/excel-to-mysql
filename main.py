from config_data import load_config
from validate_config_data import validate_config
from read_excel import read_excel_file
from create_engine import create_mysql_engine
from write_data_mysql import write_data_to_mysql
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
if __name__ == "__main__":
    main()