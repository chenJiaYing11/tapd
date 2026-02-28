import pandas as pd
import os
from datetime import datetime

def generate_markdown_report():
    """
    生成Markdown格式的缺陷统计报告
    """
    excel_file = '缺陷统计数据.xlsx'
    
    # 检查文件是否存在
    if not os.path.exists(excel_file):
        print(f"错误: 文件 {excel_file} 不存在")
        print("请先运行 export_tapd_to_excel.py 生成数据文件")
        return
    
    try:
        # 读取Excel文件
        df = pd.read_excel(excel_file, sheet_name='TAPD缺陷数据')
        
        # 创建Markdown报告
        md_content = []
        
        # 标题和基本信息
        md_content.append("# 📊 缺陷统计分析报告")
        md_content.append("")
        md_content.append(f"**🕐 生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        md_content.append(f"**📁 数据文件**: {excel_file}")
        md_content.append(f"**📈 数据总行数**: {len(df)}")
        md_content.append("")
        
        # 1. 缺陷总数
        total_bugs = len(df)
        total_bug_ids = df['缺陷ID'].tolist() if '缺陷ID' in df.columns else []
        md_content.append("## 1. 🏷️ 缺陷总数")
        md_content.append("**📋 统计逻辑**: 统计Excel文件中所有行的数量")
        md_content.append(f"**🔢 数量**: {total_bugs}")
        md_content.append(f"**📝 缺陷ID列表**: `{total_bug_ids}`")
        md_content.append("")
        
        # 2. 非缺陷数量
        non_bug_types = ['非缺陷']
        non_bug_df = df[df['缺陷划分'].isin(non_bug_types)]
        non_bug_count = non_bug_df.shape[0]
        non_bug_ids = non_bug_df['缺陷ID'].tolist() if '缺陷ID' in non_bug_df.columns else []
        md_content.append("## 2. ❌ 非缺陷数量")
        md_content.append("**📋 统计逻辑**: 筛选'缺陷划分'字段值为'非缺陷'的记录")
        md_content.append(f"**🔢 数量**: {non_bug_count}")
        md_content.append(f"**📝 非缺陷ID列表**: `{non_bug_ids}`")
        md_content.append("")
        
        # 3. 产品缺陷数量
        product_bug_types = ['产品缺陷']
        product_bug_df = df[df['缺陷划分'].isin(product_bug_types)]
        product_bug_count = product_bug_df.shape[0]
        product_bug_ids = product_bug_df['缺陷ID'].tolist() if '缺陷ID' in product_bug_df.columns else []
        md_content.append("## 3. 📱 产品缺陷数量")
        md_content.append("**📋 统计逻辑**: 筛选'缺陷划分'字段值为'产品缺陷'的记录")
        md_content.append(f"**🔢 数量**: {product_bug_count}")
        md_content.append(f"**📝 产品缺陷ID列表**: `{product_bug_ids}`")
        md_content.append("")
        
        # 4. 技术缺陷数量
        technical_bug_types = ['技术缺陷']
        technical_bugs_df = df[df['缺陷划分'].isin(technical_bug_types)]
        technical_bug_count = technical_bugs_df.shape[0]
        technical_bug_ids = technical_bugs_df['缺陷ID'].tolist() if '缺陷ID' in technical_bugs_df.columns else []
        md_content.append("## 4. 🔧 技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 筛选'缺陷划分'字段值为'技术缺陷'的记录")
        md_content.append(f"**🔢 数量**: {technical_bug_count}")
        md_content.append(f"**📝 技术缺陷ID列表**: `{technical_bug_ids}`")
        md_content.append("")
        
        # 5. 无法判断的数量
        cannot_judge_types = ['无法判断']
        cannot_judge_df = df[df['缺陷划分'].isin(cannot_judge_types)]
        cannot_judge_count = cannot_judge_df.shape[0]
        cannot_judge_ids = cannot_judge_df['缺陷ID'].tolist() if '缺陷ID' in cannot_judge_df.columns else []
        md_content.append("## 5. ❓ 无法判断的数量")
        md_content.append("**📋 统计逻辑**: 筛选'缺陷划分'字段值为'无法判断'的记录")
        md_content.append(f"**🔢 数量**: {cannot_judge_count}")
        md_content.append(f"**📝 无法判断ID列表**: `{cannot_judge_ids}`")
        md_content.append("")
        
        # 6. 未判断（空）的数量
        empty_df = df[df['缺陷划分'].isna()]
        empty_count = empty_df.shape[0]
        empty_ids = empty_df['缺陷ID'].tolist() if '缺陷ID' in empty_df.columns else []
        md_content.append("## 6. ⚪ 未判断（空）的数量")
        md_content.append("**📋 统计逻辑**: 筛选'缺陷划分'字段值为空的记录")
        md_content.append(f"**🔢 数量**: {empty_count}")
        md_content.append(f"**📝 未判断ID列表**: `{empty_ids}`")
        md_content.append("")
        
        # 7. 无效反馈数量
        invalid_feedback_values = ['否']
        invalid_feedback_df = df[df['有效报告'].isin(invalid_feedback_values)]
        invalid_feedback_count = invalid_feedback_df.shape[0]
        invalid_feedback_ids = invalid_feedback_df['缺陷ID'].tolist() if '缺陷ID' in invalid_feedback_df.columns else []
        md_content.append("## 7. 🚫 无效反馈数量")
        md_content.append("**📋 统计逻辑**: 筛选'有效报告'字段值为'否'的记录")
        md_content.append(f"**🔢 数量**: {invalid_feedback_count}")
        md_content.append(f"**📝 无效反馈ID列表**: `{invalid_feedback_ids}`")
        md_content.append("")
        
        # 8. 有效反馈数量
        valid_feedback_values = ['是']
        valid_feedback_df = df[df['有效报告'].isin(valid_feedback_values)]
        valid_feedback_count = valid_feedback_df.shape[0]
        valid_feedback_ids = valid_feedback_df['缺陷ID'].tolist() if '缺陷ID' in valid_feedback_df.columns else []
        md_content.append("## 8. ✅ 有效反馈数量")
        md_content.append("**📋 统计逻辑**: 筛选'有效报告'字段值为'是'的记录")
        md_content.append(f"**🔢 数量**: {valid_feedback_count}")
        md_content.append(f"**📝 有效反馈ID列表**: `{valid_feedback_ids}`")
        md_content.append("")
        
        # 9. 技术缺陷中P2级及以下的数量
        p2_and_below_levels = ['P2', 'P3', 'P4', 'p2', 'p3', 'p4']
        p2_and_below_technical_df = technical_bugs_df[
            technical_bugs_df['缺陷等级'].isin(p2_and_below_levels)
        ]
        p2_and_below_technical_count = p2_and_below_technical_df.shape[0]
        p2_and_below_technical_ids = p2_and_below_technical_df['缺陷ID'].tolist() if '缺陷ID' in p2_and_below_technical_df.columns else []
        md_content.append("## 9. 📉 P2级及以下技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P2、P3、P4的记录")
        md_content.append(f"**🔢 数量**: {p2_and_below_technical_count}")
        md_content.append(f"**📝 P2级及以下技术缺陷ID列表**: `{p2_and_below_technical_ids}`")
        md_content.append("")
        
        # 10. 技术缺陷中P0级别的数量
        p0_levels = ['P0', 'p0']
        p0_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isin(p0_levels)]
        p0_technical_count = p0_technical_df.shape[0]
        p0_technical_ids = p0_technical_df['缺陷ID'].tolist() if '缺陷ID' in p0_technical_df.columns else []
        md_content.append("## 10. 🔴 P0级别技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P0的记录")
        md_content.append(f"**🔢 数量**: {p0_technical_count}")
        md_content.append(f"**📝 P0级别技术缺陷ID列表**: `{p0_technical_ids}`")
        md_content.append("")
        
        # 11. 技术缺陷中P1级别的数量
        p1_levels = ['P1', 'p1']
        p1_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isin(p1_levels)]
        p1_technical_count = p1_technical_df.shape[0]
        p1_technical_ids = p1_technical_df['缺陷ID'].tolist() if '缺陷ID' in p1_technical_df.columns else []
        md_content.append("## 11. 🟠 P1级别技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P1的记录")
        md_content.append(f"**🔢 数量**: {p1_technical_count}")
        md_content.append(f"**📝 P1级别技术缺陷ID列表**: `{p1_technical_ids}`")
        md_content.append("")
        
        # 12. 技术缺陷中P2级别的数量
        p2_levels = ['P2', 'p2']
        p2_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isin(p2_levels)]
        p2_technical_count = p2_technical_df.shape[0]
        p2_technical_ids = p2_technical_df['缺陷ID'].tolist() if '缺陷ID' in p2_technical_df.columns else []
        md_content.append("## 12. 🟡 P2级别技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P2的记录")
        md_content.append(f"**🔢 数量**: {p2_technical_count}")
        md_content.append(f"**📝 P2级别技术缺陷ID列表**: `{p2_technical_ids}`")
        md_content.append("")
        
        # 13. 技术缺陷中P3级别的数量
        p3_levels = ['P3', 'p3']
        p3_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isin(p3_levels)]
        p3_technical_count = p3_technical_df.shape[0]
        p3_technical_ids = p3_technical_df['缺陷ID'].tolist() if '缺陷ID' in p3_technical_df.columns else []
        md_content.append("## 13. 🟢 P3级别技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P3的记录")
        md_content.append(f"**🔢 数量**: {p3_technical_count}")
        md_content.append(f"**📝 P3级别技术缺陷ID列表**: `{p3_technical_ids}`")
        md_content.append("")
        
        # 14. 技术缺陷中P4级别的数量
        p4_levels = ['P4', 'p4']
        p4_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isin(p4_levels)]
        p4_technical_count = p4_technical_df.shape[0]
        p4_technical_ids = p4_technical_df['缺陷ID'].tolist() if '缺陷ID' in p4_technical_df.columns else []
        md_content.append("## 14. 🔵 P4级别技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'为P4的记录")
        md_content.append(f"**🔢 数量**: {p4_technical_count}")
        md_content.append(f"**📝 P4级别技术缺陷ID列表**: `{p4_technical_ids}`")
        md_content.append("")
        
        # 15. 技术缺陷中未判断缺陷等级（为空）的数量
        empty_level_technical_df = technical_bugs_df[technical_bugs_df['缺陷等级'].isna()]
        empty_level_technical_count = empty_level_technical_df.shape[0]
        empty_level_technical_ids = empty_level_technical_df['缺陷ID'].tolist() if '缺陷ID' in empty_level_technical_df.columns else []
        md_content.append("## 15. ⚪ 未判断缺陷等级技术缺陷数量")
        md_content.append("**📋 统计逻辑**: 在技术缺陷中筛选'缺陷等级'字段为空的记录")
        md_content.append(f"**🔢 数量**: {empty_level_technical_count}")
        md_content.append(f"**📝 未判断等级技术缺陷ID列表**: `{empty_level_technical_ids}`")
        md_content.append("")
        
        # 16. 验证技术缺陷等级统计总和
        total_technical_levels = (p0_technical_count + p1_technical_count + 
                                p2_technical_count + p3_technical_count + p4_technical_count +
                                empty_level_technical_count)
        md_content.append("## 16. ✅ 技术缺陷等级统计总和验证")
        md_content.append("**📋 统计逻辑**: 验证各等级技术缺陷数量之和是否等于技术缺陷总数")
        md_content.append(f"**📊 统计总和**: {total_technical_levels}")
        md_content.append(f"**📈 技术缺陷总数**: {technical_bug_count}")
        
        if total_technical_levels != technical_bug_count:
            md_content.append("**⚠️ 注意**: 技术缺陷等级统计总和与技术缺陷总数不一致")
            md_content.append("可能存在其他未统计的等级值")
        else:
            md_content.append("**✓ 验证通过**: 统计总和与技术缺陷总数一致")
        md_content.append("")
        
        # 17. P2级及以下技术缺陷中简报逾期的数量
        overdue_status_values = ['是']
        overdue_df = p2_and_below_technical_df[p2_and_below_technical_df['是否逾期'].isin(overdue_status_values)]
        overdue_count = overdue_df.shape[0]
        overdue_ids = overdue_df['缺陷ID'].tolist() if '缺陷ID' in overdue_df.columns else []
        md_content.append("## 17. ⏰ P2级及以下技术缺陷中简报逾期的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'是否逾期'字段值为'是'的记录")
        md_content.append(f"**🔢 数量**: {overdue_count}")
        md_content.append(f"**📝 逾期缺陷ID列表**: `{overdue_ids}`")
        md_content.append("")
        
        # 18. P2级及以下技术缺陷中未逾期的数量
        not_overdue_status_values = ['否']
        not_overdue_df = p2_and_below_technical_df[p2_and_below_technical_df['是否逾期'].isin(not_overdue_status_values)]
        not_overdue_count = not_overdue_df.shape[0]
        not_overdue_ids = not_overdue_df['缺陷ID'].tolist() if '缺陷ID' in not_overdue_df.columns else []
        md_content.append("## 18. ✅ P2级及以下技术缺陷中未逾期的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'是否逾期'字段值为'否'的记录")
        md_content.append(f"**🔢 数量**: {not_overdue_count}")
        md_content.append(f"**📝 未逾期缺陷ID列表**: `{not_overdue_ids}`")
        md_content.append("")
        
        # 19. P2级及以下技术缺陷中简报是否逾期为空（无法判断）的数量
        empty_overdue_df = p2_and_below_technical_df[p2_and_below_technical_df['是否逾期'].isna()]
        empty_overdue_count = empty_overdue_df.shape[0]
        empty_overdue_ids = empty_overdue_df['缺陷ID'].tolist() if '缺陷ID' in empty_overdue_df.columns else []
        md_content.append("## 19. ❓ P2级及以下技术缺陷中简报是否逾期为空（无法判断）的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'是否逾期'字段为空的记录")
        md_content.append(f"**🔢 数量**: {empty_overdue_count}")
        md_content.append(f"**📝 逾期状态为空缺陷ID列表**: `{empty_overdue_ids}`")
        md_content.append("")
        
        # 20. 验证P2级及以下技术缺陷逾期统计总和
        total_overdue_stats = overdue_count + not_overdue_count + empty_overdue_count
        md_content.append("## 20. ✅ P2级及以下技术缺陷逾期统计总和验证")
        md_content.append("**📋 统计逻辑**: 验证各逾期状态技术缺陷数量之和是否等于P2级及以下技术缺陷总数")
        md_content.append(f"**📊 统计总和**: {total_overdue_stats}")
        md_content.append(f"**📈 P2级及以下技术缺陷总数**: {p2_and_below_technical_count}")
        
        if total_overdue_stats != p2_and_below_technical_count:
            md_content.append("**⚠️ 注意**: P2级及以下技术缺陷逾期统计总和与总数不一致")
            md_content.append("可能存在其他未统计的逾期状态值")
        else:
            md_content.append("**✓ 验证通过**: 统计总和与总数一致")
        md_content.append("")
        
        # 21. P2级及以下技术缺陷中及时处理的数量
        timely_fixed_values = ['是']
        timely_fixed_df = p2_and_below_technical_df[p2_and_below_technical_df['及时处理'].isin(timely_fixed_values)]
        timely_fixed_count = timely_fixed_df.shape[0]
        timely_fixed_ids = timely_fixed_df['缺陷ID'].tolist() if '缺陷ID' in timely_fixed_df.columns else []
        md_content.append("## 21. ⚡ P2级及以下技术缺陷中及时处理的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'及时处理'字段值为'是'的记录")
        md_content.append(f"**🔢 数量**: {timely_fixed_count}")
        md_content.append(f"**📝 及时处理缺陷ID列表**: `{timely_fixed_ids}`")
        md_content.append("")
        
        # 22. P2级及以下技术缺陷中未及时处理的数量
        not_timely_fixed_values = ['否']
        not_timely_fixed_df = p2_and_below_technical_df[p2_and_below_technical_df['及时处理'].isin(not_timely_fixed_values)]
        not_timely_fixed_count = not_timely_fixed_df.shape[0]
        not_timely_fixed_ids = not_timely_fixed_df['缺陷ID'].tolist() if '缺陷ID' in not_timely_fixed_df.columns else []
        md_content.append("## 22. 🐌 P2级及以下技术缺陷中未及时处理的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'及时处理'字段值为'否'的记录")
        md_content.append(f"**🔢 数量**: {not_timely_fixed_count}")
        md_content.append(f"**📝 未及时处理缺陷ID列表**: `{not_timely_fixed_ids}`")
        md_content.append("")
        
        # 23. P2级及以下技术缺陷中无法判断是否及时处理的数量
        cannot_judge_timely_values = ['无法判断']
        cannot_judge_timely_df = p2_and_below_technical_df[
            p2_and_below_technical_df['及时处理'].isna() | 
            p2_and_below_technical_df['及时处理'].isin(cannot_judge_timely_values)
        ]
        cannot_judge_timely_count = cannot_judge_timely_df.shape[0]
        cannot_judge_timely_ids = cannot_judge_timely_df['缺陷ID'].tolist() if '缺陷ID' in cannot_judge_timely_df.columns else []
        md_content.append("## 23. ❓ P2级及以下技术缺陷中无法判断是否及时处理的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'及时处理'字段为空或值为'无法判断'的记录")
        md_content.append(f"**🔢 数量**: {cannot_judge_timely_count}")
        md_content.append(f"**📝 无法判断及时处理缺陷ID列表**: `{cannot_judge_timely_ids}`")
        md_content.append("")
        
        # 24. 验证P2级及以下技术缺陷及时处理统计总和
        total_timely_stats = timely_fixed_count + not_timely_fixed_count + cannot_judge_timely_count
        md_content.append("## 24. ✅ P2级及以下技术缺陷及时处理统计总和验证")
        md_content.append("**📋 统计逻辑**: 验证各及时处理状态技术缺陷数量之和是否等于P2级及以下技术缺陷总数")
        md_content.append(f"**📊 统计总和**: {total_timely_stats}")
        md_content.append(f"**📈 P2级及以下技术缺陷总数**: {p2_and_below_technical_count}")
        
        if total_timely_stats != p2_and_below_technical_count:
            md_content.append("**⚠️ 注意**: P2级及以下技术缺陷及时处理统计总和与总数不一致")
            md_content.append("可能存在其他未统计的及时处理状态值")
        else:
            md_content.append("**✓ 验证通过**: 统计总和与总数一致")
        md_content.append("")
        
        # 25. P2级及以下技术缺陷中已修复的数量（状态为closed）
        closed_status_values = ['closed', 'Closed', 'CLOSED', '已关闭', '关闭']
        closed_df = p2_and_below_technical_df[
            p2_and_below_technical_df['状态'].isin(closed_status_values)
        ]
        closed_count = closed_df.shape[0]
        closed_ids = closed_df['缺陷ID'].tolist() if '缺陷ID' in closed_df.columns else []
        md_content.append("## 25. ✅ P2级及以下技术缺陷中已修复的数量")
        md_content.append("**📋 统计逻辑**: 在P2级及以下技术缺陷中筛选'状态'字段值为'closed'或'已关闭'的记录")
        md_content.append(f"**🔢 数量**: {closed_count}")
        md_content.append(f"**📝 已修复缺陷ID列表**: `{closed_ids}`")
        md_content.append("")
        
        # 26. P2级及以下技术缺陷及时修复率
        # 计算分母：P2级及以下技术缺陷的数量
        timely_repaired_denominator = p2_and_below_technical_count
        
        if timely_repaired_denominator > 0:
            timely_repaired_rate = closed_count / timely_repaired_denominator
            timely_repaired_rate_percent = timely_repaired_rate * 100
        else:
            timely_repaired_rate = 0
            timely_repaired_rate_percent = 0
        
        md_content.append("## 26. 📈 P2级及以下技术缺陷及时修复率")
        md_content.append("**📋 统计逻辑**: P2级及以下及时修复率 = P2级及以下技术缺陷中及时修复的数量 / P2级及以下技术缺陷的数量")
        md_content.append("**🧮 计算公式**: 及时修复率 = 及时修复数量 / P2级及以下技术缺陷总数")
        md_content.append(f"**🔢 及时修复数量（已关闭）**: {closed_count}")
        md_content.append(f"**📊 分母（P2级及以下技术缺陷总数）**: {timely_repaired_denominator}")
        md_content.append(f"**📈 及时修复率**: {timely_repaired_rate:.2%}")
        md_content.append(f"**📊 百分比**: {timely_repaired_rate_percent:.2f}%")
        
        # 添加评级说明
        if timely_repaired_rate_percent >= 90:
            rating = "优秀"
            rating_emoji = "🏆"
        elif timely_repaired_rate_percent >= 80:
            rating = "良好"
            rating_emoji = "👍"
        elif timely_repaired_rate_percent >= 70:
            rating = "一般"
            rating_emoji = "📊"
        elif timely_repaired_rate_percent >= 60:
            rating = "需改进"
            rating_emoji = "⚠️"
        else:
            rating = "较差"
            rating_emoji = "🔴"
        
        md_content.append(f"**🏅 评级**: {rating} {rating_emoji}")
        
        # 添加说明信息
        if timely_repaired_denominator == 0:
            md_content.append("**ℹ️ 说明**: 分母为0，无法计算有效修复率（没有P2级及以下技术缺陷记录）")
        else:
            md_content.append(f"**ℹ️ 说明**: 基于第24项统计的已修复数量计算")
        
        md_content.append("")

        # 27. P2级及以下技术缺陷及时处理率
        # 计算分母：P2级及以下技术缺陷的数量
        timely_fixed_denominator = p2_and_below_technical_df.shape[0]
        
        if timely_fixed_denominator > 0:
            timely_fixed_rate = timely_fixed_count / timely_fixed_denominator
            timely_fixed_rate_percent = timely_fixed_rate * 100
        else:
            timely_fixed_rate = 0
            timely_fixed_rate_percent = 0
        
        md_content.append("## 27. 📈 P2级及以下技术缺陷及时处理率")
        md_content.append("**📋 统计逻辑**: P2级及以下及时处理率 = P2级及以下技术缺陷中及时处理的数量 / P2级及以下技术缺陷的数量")
        md_content.append("**🧮 计算公式**: 及时处理率 = 及时处理数量 / P2级及以下技术缺陷总数")
        md_content.append(f"**🔢 及时处理数量**: {timely_fixed_count}")
        md_content.append(f"**🔢 未及时处理数量**: {not_timely_fixed_count}")
        md_content.append(f"**🔢 无法判断数量**: {cannot_judge_timely_count}")
        md_content.append(f"**📊 分母（P2级及以下技术缺陷总数）**: {timely_fixed_denominator}")
        md_content.append(f"**📈 及时处理率**: {timely_fixed_rate:.2%}")
        md_content.append(f"**📊 百分比**: {timely_fixed_rate_percent:.2f}%")
        
        # 添加评级说明
        if timely_fixed_rate_percent >= 90:
            rating = "优秀"
            rating_emoji = "🏆"
        elif timely_fixed_rate_percent >= 80:
            rating = "良好"
            rating_emoji = "👍"
        elif timely_fixed_rate_percent >= 70:
            rating = "一般"
            rating_emoji = "📊"
        elif timely_fixed_rate_percent >= 60:
            rating = "需改进"
            rating_emoji = "⚠️"
        else:
            rating = "较差"
            rating_emoji = "🔴"
        
        md_content.append(f"**🏅 评级**: {rating} {rating_emoji}")
        
        # 添加说明信息
        if timely_fixed_denominator == 0:
            md_content.append("**ℹ️ 说明**: 分母为0，无法计算有效处理率（没有P2级及以下技术缺陷记录）")
        elif cannot_judge_timely_count > 0:
            md_content.append(f"**ℹ️ 说明**: 有{cannot_judge_timely_count}条记录无法判断是否及时处理，已计入分母")
        
        md_content.append("")
        
        # 28. 技术缺陷中"结构归母"字段统计
        if '结构归母' in technical_bugs_df.columns:
            md_content.append("## 28. 🏗️ 技术缺陷中\"结构归母\"字段统计")
            md_content.append("**📋 统计逻辑**: 统计技术缺陷中'结构归母'字段各值的数量，包括空值")
            
            # 统计每个值的数量，包括空值
            # 使用dropna=False参数确保空值也被统计
            structure_counts = technical_bugs_df['结构归母'].value_counts(dropna=False).sort_index()
            structure_total = 0
            
            for value, count in structure_counts.items():
                # 处理空值 - 显示为"暂未归母"
                if pd.isna(value):
                    value_str = "暂未归母"
                else:
                    value_str = str(value)
                
                # 获取对应值的缺陷ID列表
                if pd.isna(value):
                    structure_df = technical_bugs_df[technical_bugs_df['结构归母'].isna()]
                else:
                    structure_df = technical_bugs_df[technical_bugs_df['结构归母'] == value]
                
                structure_ids = structure_df['缺陷ID'].tolist() if '缺陷ID' in structure_df.columns else []
                
                md_content.append(f"### 📍 {value_str}")
                md_content.append(f"**🔢 数量**: {count}")
                md_content.append(f"**📝 缺陷ID列表**: `{structure_ids}`")
                md_content.append("")
                
                structure_total += count
            
            # 验证统计总和
            md_content.append("### ✅ 统计总和验证")
            md_content.append("**📋 统计逻辑**: 验证'结构归母'字段统计总和是否等于技术缺陷总数")
            md_content.append(f"**📊 统计总和**: {structure_total}")
            md_content.append(f"**📈 技术缺陷总数**: {technical_bug_count}")
            
            if structure_total != technical_bug_count:
                md_content.append("**⚠️ 注意**: \"结构归母\"字段统计总和与技术缺陷总数不一致")
                md_content.append("可能存在其他未统计的值")
            else:
                md_content.append("**✓ 验证通过**: 统计总和与技术缺陷总数一致")
            md_content.append("")
        else:
            md_content.append("## 34. 🏗️ 技术缺陷中\"结构归母\"字段统计")
            md_content.append("**📋 统计逻辑**: 检查Excel文件中是否存在'结构归母'字段")
            md_content.append("**⚠️ 注意**: Excel文件中不存在\"结构归母\"字段")
            md_content.append("")

        # 数据字段信息
        md_content.append("## 📋 数据字段信息")
        md_content.append("### 📊 可用字段")
        md_content.append(f"`{list(df.columns)}`")
        md_content.append("")
        
        # 保存Markdown文件
        report_filename = f"缺陷统计报告_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(md_content))
        
        print(f"Markdown报告已生成: {report_filename}")
        print("报告内容预览:")
        print("\n".join(md_content[:20]))  # 预览前20行
        
        return md_content
        
    except Exception as e:
        print(f"读取或分析数据时出错: {e}")
        print("请检查Excel文件格式和数据内容")

def main():
    """
    主函数：执行数据分析
    """
    print("开始生成缺陷统计Markdown报告...")
    print("=" * 60)
    
    generate_markdown_report()
    
    print("=" * 60)
    print("报告生成完成！")

if __name__ == "__main__":
    main()