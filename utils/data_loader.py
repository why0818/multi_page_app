"""
数据加载工具模块
"""

import pandas as pd
import numpy as np
from typing import Optional, Union

def load_csv_data(file_path: str) -> pd.DataFrame:
    """
    加载CSV文件数据
    
    Args:
        file_path (str): CSV文件路径
    
    Returns:
        pd.DataFrame: 加载的数据框
    """
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        raise Exception(f"数据加载失败: {str(e)}")

def create_sample_data(n_rows: int = 100) -> pd.DataFrame:
    """
    创建示例数据
    
    Args:
        n_rows (int): 数据行数
    
    Returns:
        pd.DataFrame: 示例数据框
    """
    np.random.seed(42)
    
    data = pd.DataFrame({
        'ID': range(1, n_rows + 1),
        'Name': [f'Item_{i}' for i in range(1, n_rows + 1)],
        'Category': np.random.choice(['A', 'B', 'C', 'D'], n_rows),
        'Value': np.random.randint(1, 1000, n_rows),
        'Date': pd.date_range('2023-01-01', periods=n_rows, freq='D'),
        'Status': np.random.choice(['Active', 'Inactive', 'Pending'], n_rows)
    })
    
    return data

def validate_data(data: pd.DataFrame) -> dict:
    """
    验证数据质量
    
    Args:
        data (pd.DataFrame): 待验证的数据框
    
    Returns:
        dict: 验证结果
    """
    validation_results = {
        'total_rows': len(data),
        'total_columns': len(data.columns),
        'missing_values': data.isnull().sum().sum(),
        'duplicate_rows': data.duplicated().sum(),
        'data_types': data.dtypes.to_dict()
    }
    
    return validation_results