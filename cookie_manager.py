import json

class CookieManager:
    """Cookie管理工具类"""

    @staticmethod
    def get_default_headers():
        """获取默认的headers配置"""
        return {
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
    
    @staticmethod
    def parse_cookie_string(cookie_string):
        """解析cookie字符串为字典格式"""
        cookies = {}
        # 按分号分割cookie字符串
        cookie_pairs = cookie_string.split(';')
        for pair in cookie_pairs:
            pair = pair.strip()  # 去除前后空格
            if '=' in pair:
                key, value = pair.split('=', 1)  # 只分割第一个等号
                cookies[key.strip()] = value.strip()
        return cookies
    
    @staticmethod
    def load_cookies_from_file(filename="cookies.txt"):
        """从txt文件读取cookie，兼容JSON和字符串格式"""
        try:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read().strip()
            
            # 尝试解析为JSON格式
            try:
                cookies = json.loads(content)
                print(f"Cookie已从{filename}文件读取（JSON格式）")
                return cookies
            except json.JSONDecodeError:
                # 如果不是JSON格式，尝试解析为cookie字符串格式
                cookies = CookieManager.parse_cookie_string(content)
                if cookies:
                    print(f"Cookie已从{filename}文件读取（字符串格式）")
                    return cookies
                else:
                    print(f"{filename}文件格式无法识别")
                    return None
                    
        except FileNotFoundError:
            print(f"{filename}文件不存在")
            return None
    
    @staticmethod
    def get_default_cookies():
        """获取默认的cookie配置"""
        return {
            "come_from": "https%3A%2F%2Fcn.bing.com%2F",
            "__root_domain_v": ".tapd.cn",
            "_qddaz": "QD.128156821196607",
            "lastSE": "bing",
            "tapdsession": "1760769288e5b4686dafe194fa86a4b58dcdd25f9f89e15d70710be01becfc4e0a060b7c45",
            "t_u": "595bda1837ad84b743a3a3614b2cac0cf816b8d6f470cb576b824e1e7ee7533f5170c87d1e4a6ceaaa92f3c95644c821fc2ad69bcba280e0444c4713d58eb7e55af556f131aac013%7C1",
            "_t_uid": "1869211346",
            "new_worktable": "search_filter",
            "locale": "zh_CN",
            "dsc-token": "xgoJSmV1VxqW6fLm",
            "cloud_current_workspaceId": "50116108",
            "_qdda": "3-1.fc12c",
            "_qddab": "3-szl2ip.mhfyzzoi",
            "_t_crop": "54739074",
            "tapd_div": "101_2496",
            "_wt": "eyJ1aWQiOiIxODY5MjExMzQ2IiwiY29tcGFueV9pZCI6IjU0NzM5MDc0IiwiZXhwIjoxNzYxOTgzNzEyfQ%3D%3D.ab10b08bf2006e305fc5ee2db92552c8fa308d65be13d0e5392d122f345f4529",
            "t_i_token": "MTg2OTIxMTM0NiwxNzYyMTEzMDEy.e9e59782a38bb1389e08020b48b14a6ceeabd97c9c896c605885aa6be22ecd10"
        }

# 测试代码
if __name__ == "__main__":
    # 测试CookieManager功能
    loaded_cookies = CookieManager.load_cookies_from_file()
    print("加载的cookies:", loaded_cookies)