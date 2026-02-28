import os
import json
from get_bugid import search_tapd_bugs
from get_bugid_info import send_tapd_request

def complete_tapd_workflow(max_pages=None, max_details=None):
    """
    完整的TAPD工作流程：先获取缺陷ID，再根据ID获取缺陷详情
    
    参数:
        max_pages: 最大查询页数，None表示查询所有页
        max_details: 最大获取详情数量，None表示获取所有缺陷详情
        
    返回:
        tuple: (缺陷ID列表, 成功获取详情的缺陷数量)
    """
    print("=== 开始TAPD完整工作流程 ===")
    
    # 1. 获取缺陷ID列表
    print("\n步骤1: 获取缺陷ID列表")
    bug_ids = search_tapd_bugs(max_pages=max_pages)
    
    if not bug_ids:
        print("获取缺陷ID失败，工作流程终止")
        return None, 0
    
    print(f"成功获取 {len(bug_ids)} 个缺陷ID")
    
    # 2. 获取缺陷详情
    print("\n步骤2: 获取缺陷详情")
    success_count = 0
    
    # 限制获取详情的数量
    if max_details is not None:
        bug_ids_to_process = bug_ids[:max_details]
        print(f"将获取前 {max_details} 个缺陷的详情")
    else:
        bug_ids_to_process = bug_ids
        print(f"将获取所有 {len(bug_ids)} 个缺陷的详情")
    
    for i, bug_id in enumerate(bug_ids_to_process, 1):
        print(f"\n正在获取缺陷 {i}/{len(bug_ids_to_process)}: {bug_id}")
        
        # 使用现有的send_tapd_request函数获取缺陷详情
        result = send_tapd_request(bug_id)
        
        if result:
            success_count += 1
            print(f"✅ 缺陷 {bug_id} 详情获取成功")
        else:
            print(f"❌ 缺陷 {bug_id} 详情获取失败")
        
        # 添加延迟避免请求过快
        import time
        time.sleep(1)
    
    # 3. 保存所有缺陷ID到report文件夹
    print("\n步骤3: 保存缺陷ID列表")
    report_dir = "report"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    
    all_bug_ids_file = os.path.join(report_dir, "all_bug_ids.json")
    with open(all_bug_ids_file, "w", encoding="utf-8") as f:
        json.dump(bug_ids, f, ensure_ascii=False, indent=2)
    print(f"所有缺陷ID已保存到 {all_bug_ids_file}")
    
    # 4. 打印最终结果
    print("\n" + "="*60)
    print("=== TAPD工作流程完成 ===")
    print(f"总缺陷ID数量: {len(bug_ids)}")
    print(f"成功获取详情数量: {success_count}")
    print(f"失败获取详情数量: {len(bug_ids_to_process) - success_count}")
    
    if success_count < len(bug_ids_to_process):
        print(f"⚠️  注意: 部分缺陷详情获取失败")
    
    print("="*60 + "\n")
    
    return bug_ids, success_count

def get_bug_details_only(bug_ids, max_details=None):
    """
    仅获取缺陷详情（不重新获取缺陷ID）
    
    参数:
        bug_ids: 缺陷ID列表
        max_details: 最大获取详情数量，None表示获取所有缺陷详情
        
    返回:
        int: 成功获取详情的缺陷数量
    """
    if not bug_ids:
        print("缺陷ID列表为空")
        return 0
    
    print("=== 开始获取缺陷详情 ===")
    success_count = 0
    
    # 限制获取详情的数量
    if max_details is not None:
        bug_ids_to_process = bug_ids[:max_details]
        print(f"将获取前 {max_details} 个缺陷的详情")
    else:
        bug_ids_to_process = bug_ids
        print(f"将获取所有 {len(bug_ids)} 个缺陷的详情")
    
    for i, bug_id in enumerate(bug_ids_to_process, 1):
        print(f"\n正在获取缺陷 {i}/{len(bug_ids_to_process)}: {bug_id}")
        
        # 使用现有的send_tapd_request函数获取缺陷详情
        result = send_tapd_request(bug_id)
        
        if result:
            success_count += 1
            print(f"✅ 缺陷 {bug_id} 详情获取成功")
        else:
            print(f"❌ 缺陷 {bug_id} 详情获取失败")
        
        # 添加延迟避免请求过快
        import time
        time.sleep(1)
    
    print(f"\n获取缺陷详情完成: {success_count}/{len(bug_ids_to_process)} 成功")
    return success_count

if __name__ == "__main__":
    # 使用示例：
    
    # 1. 完整工作流程：获取所有缺陷ID和详情
    print("=== 示例1: 完整工作流程（获取所有缺陷）===")
    bug_ids, success_count = complete_tapd_workflow()
    
    # 2. 完整工作流程：只获取前3页缺陷和前10个详情（用于测试）
    # print("\n=== 示例2: 完整工作流程（限制数量）===")
    # bug_ids, success_count = complete_tapd_workflow(max_pages=3, max_details=10)
    
    # 3. 仅获取缺陷详情（如果已经有缺陷ID列表）
    # print("\n=== 示例3: 仅获取缺陷详情 ===")
    # if bug_ids:
    #     success_count = get_bug_details_only(bug_ids, max_details=5)
    
    # 4. 从文件加载缺陷ID并获取详情
    # print("\n=== 示例4: 从文件加载缺陷ID并获取详情 ===")
    # try:
    #     with open("report/all_bug_ids.json", "r", encoding="utf-8") as f:
    #         loaded_bug_ids = json.load(f)
    #     print(f"从文件加载了 {len(loaded_bug_ids)} 个缺陷ID")
    #     success_count = get_bug_details_only(loaded_bug_ids, max_details=5)
    # except FileNotFoundError:
    #     print("缺陷ID文件不存在，请先运行完整工作流程")