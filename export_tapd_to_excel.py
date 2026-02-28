import os
import json
import pandas as pd
import glob
from datetime import datetime

def extract_bug_data_from_json(file_path):
    """
    从JSON文件中提取指定的缺陷数据字段
    
    Args:
        file_path (str): JSON文件路径
        
    Returns:
        dict: 包含提取字段的字典，如果解析失败返回None
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        bug_info = data.get('bug_info', {})
        copy_info = data.get('copy_info', {})
        
        # 提取指定的字段
        extracted_data = {
            'ID': bug_info.get('ID', ''),
            'title': bug_info.get('title', ''),
            'reporter': bug_info.get('reporter', ''),
            'created': bug_info.get('created', ''),
            'custom_field_100': bug_info.get('custom_field_100', ''),
            'resolved': bug_info.get('resolved', ''),
            'closed': bug_info.get('closed', ''),
            'due': bug_info.get('due', ''),
            'current_owner': bug_info.get('current_owner', ''),
            'status': bug_info.get('status', ''),
            'custom_field_two': bug_info.get('custom_field_two', ''),
            'custom_field_four': bug_info.get('custom_field_four', ''),
            'custom_field_five': bug_info.get('custom_field_five', ''),
            'custom_field_6': bug_info.get('custom_field_6', ''),
            'custom_field_7': bug_info.get('custom_field_7', ''),
            'custom_field_8': bug_info.get('custom_field_8', ''),
            'custom_field_9': bug_info.get('custom_field_9', ''),
            'custom_field_10': bug_info.get('custom_field_10', ''),
            'custom_field_11': bug_info.get('custom_field_11', ''),
            'custom_field_12': bug_info.get('custom_field_12', ''),
            'custom_field_13': bug_info.get('custom_field_13', ''),
            'custom_field_one': bug_info.get('custom_field_one', ''),
            'url': copy_info.get('url', '')
        }
        
        return extracted_data
        
    except Exception as e:
        print(f"解析文件 {file_path} 时出错: {e}")
        return None

def get_all_tapd_json_files(report_dir):
    """
    获取report文件夹下所有tapd_response开头的JSON文件
    
    Args:
        report_dir (str): report文件夹路径
        
    Returns:
        list: JSON文件路径列表
    """
    pattern = os.path.join(report_dir, 'tapd_response_*.json')
    json_files = glob.glob(pattern)
    return sorted(json_files)  # 按文件名排序

def export_tapd_to_excel(report_dir, output_file=None):
    """
    将report文件夹下的tapd_response JSON文件导出到Excel
    
    Args:
        report_dir (str): report文件夹路径
        output_file (str, optional): 输出Excel文件路径，默认为当前目录下的tapd_export.xlsx
        
    Returns:
        bool: 导出是否成功
    """
    if output_file is None:
        output_file = '缺陷统计数据.xlsx'
    
    # 检查输出文件是否已存在或被占用
    if os.path.exists(output_file):
        try:
            # 尝试打开文件检查是否被占用
            with open(output_file, 'a') as f:
                pass
            print(f"警告: 输出文件 {output_file} 已存在，将被覆盖")
        except PermissionError:
            print(f"错误: 文件 {output_file} 被占用，请关闭Excel或选择其他文件名")
            return False
    
    # 获取所有JSON文件
    json_files = get_all_tapd_json_files(report_dir)
    
    if not json_files:
        print(f"在目录 {report_dir} 中未找到tapd_response开头的JSON文件")
        return False
    
    print(f"找到 {len(json_files)} 个JSON文件，开始处理...")
    
    all_bug_data = []
    processed_count = 0
    error_count = 0
    
    for json_file in json_files:
        bug_data = extract_bug_data_from_json(json_file)
        
        if bug_data is not None:
            all_bug_data.append(bug_data)
            processed_count += 1
        else:
            error_count += 1
        
        # 显示进度
        if processed_count % 10 == 0:
            print(f"已处理 {processed_count} 个文件...")
    
    if not all_bug_data:
        print("没有成功提取到任何数据")
        return False
    
    # 创建DataFrame
    df = pd.DataFrame(all_bug_data)
    
    # 定义字段的中文名称映射（用于Excel表头）
    column_mapping = {
        'ID': '缺陷ID',
        'title': '标题',
        'reporter': '创建人',
        'created': '创建时间',
        'custom_field_100': '问题开始时间',
        'resolved': '解决时间',
        'closed': '关闭时间',
        'due': '预计结束时间',
        'current_owner': '处理人',
        'status': '状态',
        'custom_field_two': '责任人',
        'custom_field_four': '是否逾期',
        'custom_field_five': '有效报告',
        'custom_field_6': '缺陷等级',
        'custom_field_7': '缺陷划分',
        'custom_field_8': '反馈人',
        'custom_field_9': '公司名称',
        'custom_field_10': '商户编号',
        'custom_field_11': '引入项目',
        'custom_field_12': '反馈时间',
        'custom_field_13': '影响范围',
        'url': 'URL链接',
        'custom_field_one': '结构归母'
    }
    
    # 重命名列
    df.rename(columns=column_mapping, inplace=True)
    
    # 添加是否历史问题列
    def is_historical_issue(row):
        """
        判断是否为历史问题
        逻辑：如果问题开始时间在解决时间的6个月前，则是历史问题
        如果问题开始时间字段为空则为否
        """
        start_time = row.get('问题开始时间', '')
        resolved_time = row.get('解决时间', '')
        
        # 如果问题开始时间为空，返回"否"
        if not start_time:
            return "否"
        
        # 如果解决时间为空，无法判断，返回"否"
        if not resolved_time:
            return "否"
        
        try:
            # 将字符串转换为datetime对象
            start_dt = pd.to_datetime(start_time)
            resolved_dt = pd.to_datetime(resolved_time)
            
            # 计算时间差（月份）
            months_diff = (resolved_dt.year - start_dt.year) * 12 + (resolved_dt.month - start_dt.month)
            
            # 如果开始时间在解决时间的6个月前或更早，则是历史问题
            if months_diff >= 6:
                return "是"
            else:
                return "否"
                
        except Exception:
            # 如果日期解析失败，返回"否"
            return "否"
    
    # 应用函数添加新列
    df['是否历史问题'] = df.apply(is_historical_issue, axis=1)
    
    # 添加及时处理列
    def is_timely_fixed(row):
        """
        判断是否及时处理
        逻辑：预计结束时间大于或等于解决时间为"是"，只判断到天
        如果没有预计结束时间或没有解决时间判断为"无法判断"
        """
        due_time = row.get('预计结束时间', '')
        resolved_time = row.get('解决时间', '')
        
        # 如果预计结束时间为空或解决时间为空，返回"无法判断"
        if not due_time or not resolved_time:
            return "无法判断"
        
        try:
            # 将字符串转换为datetime对象，只取日期部分（忽略时分秒）
            due_dt = pd.to_datetime(due_time).normalize()  # normalize()方法将时间设为00:00:00
            resolved_dt = pd.to_datetime(resolved_time).normalize()
            
            # 判断预计结束时间是否大于或等于解决时间
            if due_dt >= resolved_dt:
                return "是"
            else:
                return "否"
                
        except Exception:
            # 如果日期解析失败，返回"无法判断"
            return "无法判断"
    
    # 应用函数添加新列
    df['及时处理'] = df.apply(is_timely_fixed, axis=1)
    
    try:
        # 创建Excel写入器，添加更好的错误处理
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                # 创建Excel写入器
                with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
                    # 写入主数据表
                    df.to_excel(writer, sheet_name='TAPD缺陷数据', index=False)
                    
                    # 获取工作表对象进行格式设置
                    worksheet = writer.sheets['TAPD缺陷数据']
                    
                    # 设置列宽
                    column_widths = {
                        '缺陷ID': 15,
                        '标题': 50,
                        '创建人': 8,
                        '创建时间': 18,
                        '问题开始时间': 18,
                        '解决时间': 18,
                        '关闭时间': 18,
                        '预计结束时间': 18,
                        '处理人': 8,
                        '状态': 10,
                        '责任人': 8,
                        '是否逾期': 8,
                        '有效报告': 8,
                        '缺陷等级': 8,
                        '缺陷划分': 8,
                        '反馈人': 8,
                        '公司名称': 20,
                        '商户编号': 12,
                        '引入项目': 25,
                        '反馈时间': 18,
                        '影响范围': 25,
                        'URL链接': 40,
                        '结构归母': 20,
                        '是否历史问题': 10,
                        '及时处理': 15  # 修改为及时处理列
                    }
                    
                    for col_idx, column in enumerate(df.columns, 1):
                        col_letter = chr(64 + col_idx)  # A, B, C, ...
                        if column in column_widths:
                            worksheet.column_dimensions[col_letter].width = column_widths[column]
                        else:
                            worksheet.column_dimensions[col_letter].width = 15
                    
                    # 冻结首行
                    worksheet.freeze_panes = 'A2'
                
                print(f"导出成功！文件已保存为: {output_file}")
                print(f"统计信息:")
                print(f"  总文件数: {len(json_files)}")
                print(f"  成功处理: {processed_count}")
                print(f"  处理失败: {error_count}")
                
                return True
                
            except PermissionError as e:
                retry_count += 1
                if retry_count < max_retries:
                    print(f"文件被占用，尝试第 {retry_count + 1} 次重试...")
                    import time
                    time.sleep(2)  # 等待2秒后重试
                    
                    # 清理临时文件
                    temp_dir = os.environ.get('TEMP', 'C:\\Temp')
                    openpyxl_pattern = os.path.join(temp_dir, 'openpyxl.*')
                    import glob
                    temp_files = glob.glob(openpyxl_pattern)
                    for temp_file in temp_files:
                        try:
                            os.remove(temp_file)
                        except:
                            pass
                else:
                    print(f"错误: 文件被占用，重试 {max_retries} 次后仍然失败")
                    print("请关闭所有Excel进程后重试")
                    return False
            except Exception as e:
                print(f"导出到Excel时出错: {e}")
                return False
        
    except Exception as e:
        print(f"导出过程中发生未知错误: {e}")
        return False

def main():
    """
    主函数：执行导出操作
    """
    # 设置report文件夹路径
    report_dir = os.path.join(os.getcwd(), 'report')
    
    # 检查report文件夹是否存在
    if not os.path.exists(report_dir):
        print(f"错误: report文件夹不存在: {report_dir}")
        print("请确保脚本在包含report文件夹的目录中运行")
        return
    
    print("开始导出TAPD缺陷数据到Excel...")
    print(f"数据源目录: {report_dir}")
    
    # 执行导出
    success = export_tapd_to_excel(report_dir)
    
    if success:
        print("\n导出完成！")
    else:
        print("\n导出失败，请检查错误信息")

# 使用示例
if __name__ == "__main__":
    main()