def validate_config(config:dict)-> None:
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
