# Excel 数据导入 MySQL 项目

## 项目功能

读取 Excel 工资表，使用 pandas 处理数据，并把结果写入 MySQL 数据库。

当前流程：

1. 从 `.env` 读取数据库配置
2. 检查配置是否完整
3. 读取 Excel 文件
4. 创建 MySQL 连接引擎
5. 将 DataFrame 写入 MySQL 表
6. 在 MySQL Workbench 中查询验证

## 项目结构

```text
SQL_DATA/
├── pandas_to_mysql.py   # 主程序
├── .env                 # 本地数据库配置（不提交到 GitHub）
├── .env.example         # 配置模板
├── requirements.txt     # Python 依赖
├── .gitignore           # Git 忽略规则
├── README.md             # 项目说明
└── 最终工资单.xlsx        # 示例 Excel 文件