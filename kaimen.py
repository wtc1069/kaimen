import requests
import json

url = "https://pabaspmj.szxhdz.com:18000/xhapp/service/iacs/info/house/host/commandByHouseHostId"

params = {
  'token': "eyJhbGciOiJIUzUxMiJ9.eyJhdXRob3JpdGllcyI6Ik5vIHBlcm1pc3Npb24iLCJzdWIiOiIxODc3NjY2NTc0MiIsImV4cCI6MTc1OTk1MTM3NH0.JSv1DI47OzC1G1lny1tbJQJxehwPKX0rhCbWURWE5JUJfSd9jwiNhyMny0j6169hWw8IDALiFBx_VtnHXCaI9Q"
}

payload = {
  "houseHostId": "9f82593d-5ed1-4b56-94e7-9c4a81ce99ab",
  "peopleId": "7a6bd8c6-f5c3-4f95-a7f5-c8596f92b5d0",
  "roleType": "0"
}

headers = {
  'Host': "pabaspmj.szxhdz.com:18000",
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x63090a13) UnifiedPCWindowsWechat(0xf254171e) XWEB/18787",
  'Content-Type': "application/json",
  'xweb_xhr': "1",
  'token': "eyJhbGciOiJIUzUxMiJ9.eyJhdXRob3JpdGllcyI6Ik5vIHBlcm1pc3Npb24iLCJzdWIiOiIxODc3NjY2NTc0MiIsImV4cCI6MTc1OTk1MTM3NH0.JSv1DI47OzC1G1lny1tbJQJxehwPKX0rhCbWURWE5JUJfSd9jwiNhyMny0j6169hWw8IDALiFBx_VtnHXCaI9Q",
  'Sec-Fetch-Site': "cross-site",
  'Sec-Fetch-Mode': "cors",
  'Sec-Fetch-Dest': "empty",
  'Referer': "https://servicewechat.com/wx96b402354b6b08de/45/page-frame.html",
  'Accept-Language': "zh-CN,zh;q=0.9"
}

response = requests.post(url, params=params, data=json.dumps(payload), headers=headers)

try:
    result = response.json()
    print(f"服务器返回: {response.text}")
    
    if result.get("message") == "操作成功":
        print("\n=== 开门成功！ ===")
    else:
        print(f"\n=== 开门失败: {result.get('message')} ===")
except Exception as e:
    print(f"请求发生错误: {e}")
    print(f"原始响应: {response.text}")