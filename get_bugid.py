import requests
import json
import os
from cookie_manager import CookieManager

class TAPDSearch:
    """TAPD搜索API类 - 用于搜索缺陷列表"""
    
    def __init__(self):
        """初始化搜索请求参数"""
        self.url = "https://www.tapd.cn/api/search_filter/search_filter/search"
        self.headers = {
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
            'content-type': 'application/json',
            'origin': 'https://www.tapd.cn',
            'priority': 'u=1, i',
            'referer': 'https://www.tapd.cn/tapd_fe/worktable/search?queryToken=a071174f78e085c2c078cba4cc952e0d',
            'sec-ch-ua': '"Microsoft Edge";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0'
        }
        
        # 搜索请求数据
        self.data = {
            "workspace_ids": "50116108",
            "search_data": json.dumps({
                "data": [
                    {
                        "entity": "bug",
                        "fieldDisplayName": "反馈时间",
                        "fieldSubEntityType": "",
                        "fieldIsSystem": "0",
                        "fieldOption": "like",
                        "fieldSystemName": "反馈时间",
                        "fieldType": "text",
                        "selectOption": [],
                        "value": "2026-01",
                        "id": "4"
                    }
                ],
                "optionType": "AND",
                "needInit": "1"
            }),
            "obj_type": "bug",
            "search_type": "advanced",
            "page": 1,
            "perpage": "20",
            "block_size": 50,
            "parallel_token": "",
            "order_field": "created",
            "order_value": "desc",
            "show_fields": [],
            "extra_fields": [],
            "display_mode": "list",
            "version": "1.1.0",
            "only_gen_token": 0,
            "exclude_workspace_configs": [],
            "from_pro_dashboard": 1,
            "dsc_token": "xgoJSmV1VxqW6fLm"
        }
    
    def search_bugs(self, cookies_filename="cookies.txt", max_pages=None):
        """
        搜索缺陷列表（支持分页查询）
        
        参数:
            cookies_filename: cookie文件名
            max_pages: 最大查询页数，None表示查询所有页
            
        返回:
            list: 所有缺陷ID列表，如果失败返回None
        """
        # 从文件读取cookie
        cookies = CookieManager.load_cookies_from_file(cookies_filename)
        if cookies is None:
            print("无法读取cookie，请检查cookies.txt文件")
            return None
        
        try:
            all_bug_ids = []  # 存储所有缺陷ID
            current_page = 1  # 当前页码
            total_count = 0    # 总缺陷数
            has_more_data = True  # 是否还有更多数据
            
            print("开始分页搜索缺陷列表...")
            
            while has_more_data:
                # 更新当前页码
                self.data["page"] = current_page
                print(f"\n正在查询第 {current_page} 页...")
                
                # 发送POST请求到搜索API
                response = requests.post(self.url, headers=self.headers, cookies=cookies, json=self.data)
                
                # 检查请求是否成功
                if response.status_code == 200:
                    response_data = response.json()
                    
                    # 解析JSON响应
                    if "data" in response_data:
                        result = response_data['data']['list']
                        
                        # 如果是第一页，获取总缺陷数（确保转换为整数）
                        if current_page == 1:
                            total_count_str = response_data['data']['total_count']
                            total_count = int(total_count_str)  # 转换为整数
                            print(f"找到的缺陷总数: {total_count}")
                            print(f"每页显示数量: {self.data['perpage']}")
                        
                        # 提取当前页的缺陷ID
                        current_page_bug_ids = self._extract_bug_ids(result)
                        all_bug_ids.extend(current_page_bug_ids)
                        
                        print(f"第 {current_page} 页找到 {len(current_page_bug_ids)} 个缺陷")
                        
                        # 检查是否还有更多数据（使用整数比较）
                        if len(result) == 0:
                            print("没有更多数据，停止查询")
                            has_more_data = False
                        elif len(all_bug_ids) >= total_count:
                            print(f"已获取所有 {total_count} 个缺陷，停止查询")
                            has_more_data = False
                        elif max_pages is not None and current_page >= max_pages:
                            print(f"已达到最大查询页数 {max_pages}，停止查询")
                            has_more_data = False
                        else:
                            current_page += 1
                            # 添加延迟避免请求过快
                            import time
                            time.sleep(0.5)
                    else:
                        print("响应数据格式错误")
                        has_more_data = False
                else:
                    print(f"第 {current_page} 页请求失败! 状态码: {response.status_code}")
                    print(f"响应内容: {response.text}")
                    has_more_data = False
                
            # 保存所有缺陷ID到文件
            if all_bug_ids:
                # 确保report文件夹存在
                report_dir = "report"
                if not os.path.exists(report_dir):
                    os.makedirs(report_dir)
                
                filename = os.path.join(report_dir, f"all_bug_ids_page_{current_page}.json")
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(all_bug_ids, f, ensure_ascii=False, indent=2)
                print(f"\n所有缺陷ID已保存到 {filename}")
                
                # 打印最终结果
                self._print_final_results(all_bug_ids, total_count)
                
            return all_bug_ids
                
        except requests.exceptions.RequestException as e:
            print(f"搜索请求异常: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"JSON解析错误: {e}")
            print(f"响应内容: {response.text}")
            return None
        except KeyError as e:
            print(f"响应数据格式错误，缺少键: {e}")
            return None
        except ValueError as e:
            print(f"数据类型转换错误: {e}")
            return None
    
    def _print_final_results(self, all_bug_ids, total_count):
        """打印最终搜索结果"""
        print("\n" + "="*50)
        print("=== 搜索完成 ===")
        print(f"总缺陷数: {total_count}")
        print(f"成功获取缺陷数: {len(all_bug_ids)}")
        
        if len(all_bug_ids) < total_count:
            print(f"⚠️  注意: 只获取了 {len(all_bug_ids)}/{total_count} 个缺陷")
        
        if all_bug_ids:
            print("\n前10个缺陷ID:")
            for i, bug_id in enumerate(all_bug_ids[:10], 1):
                print(f"{i}. {bug_id}")
            
            if len(all_bug_ids) > 10:
                print(f"... 还有 {len(all_bug_ids) - 10} 个缺陷")
        
        print("="*50 + "\n")
    
    def _extract_bug_ids(self, result_list):
        """
        从API响应结果中提取缺陷ID
        
        参数:
            result_list: API响应中的缺陷列表
            
        返回:
            list: 缺陷ID列表
        """
        bug_ids = []
        try:
            for item in result_list:
                # 从缺陷对象中提取ID
                if isinstance(item, dict) and "id" in item:
                    bug_ids.append(item["id"])
                elif isinstance(item, dict) and "bug_id" in item:
                    bug_ids.append(item["bug_id"])
            
            return bug_ids
        except Exception as e:
            print(f"提取缺陷ID时出错: {e}")
            return []

def search_tapd_bugs(max_pages=None):
    """
    搜索TAPD缺陷列表（支持分页）
    
    参数:
        max_pages: 最大查询页数，None表示查询所有页
        
    返回:
        list: 缺陷ID列表
    """
    search = TAPDSearch()
    return search.search_bugs(max_pages=max_pages)

if __name__ == "__main__":
    # 如果需要重新保存cookie为JSON格式，取消下面的注释
    # CookieManager.save_cookies_to_file(CookieManager.get_default_cookies())
    
    # 使用示例：
    # 1. 搜索所有缺陷列表（分页查询）
    print("=== 搜索所有缺陷列表（分页查询）===")
    bug_ids = search_tapd_bugs()  # 不传参数表示查询所有页
    
    # 2. 只查询前3页（用于测试）
    # print("=== 搜索前3页缺陷列表 ===")
    # bug_ids = search_tapd_bugs(max_pages=3)
    
    if bug_ids:
        # 3. 批量获取缺陷详细信息（可选）
        print("\n=== 批量获取缺陷详细信息（可选）===")
        print(f"找到 {len(bug_ids)} 个缺陷，正在批量获取详细信息")
        # 这里可以添加批量获取详细信息的逻辑
        # for i, bug_id in enumerate(bug_ids[:5], 1):  # 只获取前5个
        #     print(f"正在获取缺陷 {i}/{min(5, len(bug_ids))}: {bug_id}")
        #     # send_tapd_request(bug_id)