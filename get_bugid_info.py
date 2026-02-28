import requests
import json
import os
from cookie_manager import CookieManager

class TAPDRequest:
    """TAPD API请求类 - 用于获取缺陷详细信息"""
    
    def __init__(self, entity_id="1150116108001000884"):
        """
        初始化TAPD请求
        
        参数:
            entity_id: 缺陷ID，默认为1150116108001000884
        """
        self.url = "https://www.tapd.cn/api/aggregation/workitem_aggregation/common_get_info"
        self.headers = {
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
            "Connection": "keep-alive",
            "Content-Type": "application/json",
            "Origin": "https://www.tapd.cn",
            "Referer": "https://www.tapd.cn/tapd_fe/50116108/bug/detail/1150116108001000878",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0",
            "sec-ch-ua": "\"Microsoft Edge\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\""
        }
        self.entity_id = entity_id
        self.data = {
            "workspace_id": "50116108",
            "entity_id": entity_id,
            "entity_type": "bug",
            "api_controller_prefix": "",
            "enable_description": "true",
            "is_detail": 1,
            "blacklist_fields": [],
            "identifier": "app_for_editor,app_for_obj_more,app_for_obj_dialog_dropdown,app_for_obj_detail_panel,app_for_obj_detail_bottom_card,app_for_obj_attachment,app_for_obj_copy_link,app_for_obj_additional_panel",
            "installed_app_entity": {
                "obj_id": entity_id,
                "obj_type": "bug",
                "obj_name": "缺陷"
            },
            "has_edit_rule_fields": [],
            "is_archived": 0,
            "is_assistant_exec_log": 1,
            "dsc_token": "xgoJSmV1VxqW6fLm"
        }
    
    def send_request(self, cookies_filename="cookies.txt"):
        """发送TAPD API请求"""
        # 从文件读取cookie
        cookies = CookieManager.load_cookies_from_file(cookies_filename)
        if cookies is None:
            print("无法读取cookie，请检查cookies.txt文件")
            return None
        
        try:
            # Send POST request
            response = requests.post(self.url, headers=self.headers, cookies=cookies, json=self.data)
            
            # Check if request was successful
            if response.status_code == 200:
                print("请求成功!")
                print(f"状态码: {response.status_code}")
                print(f"查询的缺陷ID: {self.entity_id}")
                
                # Parse JSON response
                result = {
                    "bug_info": response.json()['data']['get_info_ret']['data']['Bug'],
                    "copy_info": response.json()['data']['get_info_ret']['data']['copy_info']
                }
                
                
                # 确保report文件夹存在
                report_dir = "report"
                if not os.path.exists(report_dir):
                    os.makedirs(report_dir)
                
                # Save response to file with entity_id in filename (保存到report文件夹)
                filename = os.path.join(report_dir, f"tapd_response_{self.entity_id}.json")
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)
                print(f"响应已保存到 {filename}")
                
                # Print some key information
                self._print_bug_info(result)
                
                return result
            else:
                print(f"请求失败! 状态码: {response.status_code}")
                print(f"响应内容: {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"请求异常: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"JSON解析错误: {e}")
            print(f"响应内容: {response.text}")
            return None
    
    def _print_bug_info(self, result):
        """打印缺陷信息"""
        if "data" in result and "get_info_ret" in result["data"]:
            bug_info = result["data"]["get_info_ret"]["data"]["Bug"]
            print("\n=== 缺陷详细信息 ===")
            print(f"缺陷ID: {self.entity_id}")
            print(f"缺陷标题: {bug_info.get('title', 'N/A')}")
            print(f"缺陷状态: {bug_info.get('status', 'N/A')}")
            print(f"创建人: {bug_info.get('reporter', 'N/A')}")
            print(f"处理人: {bug_info.get('current_owner', 'N/A')}")
            print("==================\n")

def send_tapd_request(entity_id="1150116108001000884"):
    """
    发送TAPD API请求（兼容旧版本）
    
    参数:
        entity_id: 缺陷ID，默认为1150116108001000884
        
    返回:
        dict: 缺陷详细信息
    """
    tapd_request = TAPDRequest(entity_id)
    return tapd_request.send_request()

if __name__ == "__main__":
    # 如果需要重新保存cookie为JSON格式，取消下面的注释
    # CookieManager.save_cookies_to_file(CookieManager.get_default_cookies())
    
    # 使用示例：
    # 1. 查询默认缺陷
    # print("=== 查询默认缺陷 ===")
    # send_tapd_request()
    
    # 2. 查询特定缺陷
    # print("\n=== 查询特定缺陷 ===")
    # specific_bug_id = "1150116108001000878"  # 替换为您要查询的缺陷ID
    # send_tapd_request(specific_bug_id)
    
    # 3. 批量查询多个缺陷
    print("\n=== 批量查询多个缺陷 ===")
    bug_ids = ["1150116108001000884", "1150116108001000878"]  # 替换为您要查询的缺陷ID列表
    for bug_id in bug_ids:
        print(f"\n正在查询缺陷ID: {bug_id}")
        send_tapd_request(bug_id)