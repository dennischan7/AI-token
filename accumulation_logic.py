import os
import json
from datetime import datetime

def update_accumulation(input_t, output_t):
    path = "/root/clawd/memory/token_accumulation.json"
    data = {"total_in": 0, "total_out": 0, "last_updated": ""}
    
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
            
    data["total_in"] += input_t
    data["total_out"] += output_t
    data["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return data

# 在 AI-msg 每次生成视频或总结时调用
