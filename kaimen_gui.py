import tkinter as tk
from tkinter import messagebox
import requests
import json
import threading

def open_door_logic():
    # Update status
    btn_open.config(state=tk.DISABLED, text="正在开门...")
    lbl_status.config(text="状态: 正在请求服务器...", fg="blue")
    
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
    
    try:
        response = requests.post(url, params=params, data=json.dumps(payload), headers=headers)
        result = response.json()
        
        if result.get("message") == "操作成功":
            lbl_status.config(text="状态: 开门成功！", fg="green")
            messagebox.showinfo("成功", "开门成功！")
        else:
            msg = result.get('message', '未知错误')
            lbl_status.config(text=f"状态: 失败 - {msg}", fg="red")
            messagebox.showerror("失败", f"开门失败: {msg}")
            
    except Exception as e:
        lbl_status.config(text=f"状态: 请求错误", fg="red")
        messagebox.showerror("错误", f"发生错误: {str(e)}")
    finally:
        btn_open.config(state=tk.NORMAL, text="一键开门")

def on_click():
    # Run in a separate thread to not freeze GUI
    threading.Thread(target=open_door_logic).start()

# Setup GUI
root = tk.Tk()
root.title("一键开门工具")
root.geometry("300x200")
root.resizable(False, False)

# Center window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width - 300) // 2
y = (screen_height - 200) // 2
root.geometry(f"300x200+{x}+{y}")

# UI Elements
tk.Label(root, text="门禁控制系统", font=("Arial", 16, "bold")).pack(pady=20)

btn_open = tk.Button(root, text="一键开门", font=("Arial", 14), bg="#007AFF", fg="white", command=on_click, height=2, width=15)
btn_open.pack(pady=10)

lbl_status = tk.Label(root, text="状态: 等待操作", fg="#666")
lbl_status.pack(pady=10)

root.mainloop()
