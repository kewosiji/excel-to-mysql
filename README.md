# Excel 数据导入 MySQL 项目

## 项目功能

读取 Excel 工资表，使用 pandas 处理数据，并将结果写入 MySQL 数据库。

当前程序已经拆分为多个 Python 模块，每个模块只负责一类功能，主程序通过入口文件 `main.py` 串联执行。

## 当前流程

1. 从 `.env` 读取数据库和文件配置
2. 检查必要配置是否完整
3. 读取 Excel 工资表
4. 创建 MySQL 连接引擎
5. 将 DataFrame 写入 MySQL 数据表
6. 在 MySQL Workbench 中查询验证结果

## 项目结构

```text
SQL_DATA/
├── main.py                      # 程序入口，负责调用各个模块
├── config_data.py               # 读取 .env 配置
├── validate_config_data.py      # 检查配置是否完整
├── read_excel.py                # 读取 Excel 文件
├── create_engine.py             # 创建 MySQL 连接引擎
├── write_data_mysql.py          # 将 DataFrame 写入 MySQL
├── .env                         # 本地数据库配置，不提交到 GitHub
├── .env.example                 # 配置模板
├── .gitignore                   # Git 忽略规则
├── requirements.txt             # Python 依赖清单
├── README.md                    # 项目说明
└── 最终工资单.xlsx               # 示例 Excel 文件