#!/usr/bin/env python3
"""
Telegram 流式輸出腳本
使用 editMessageText 逐步更新消息，實現流式輸出效果
"""

import time
import requests
import sys

BOT_TOKEN = "8138807650:AAG0k3Onu4WtmPT6EVwgKSKmgOd5OCNgM5k"
CHAT_ID = "877708648"

API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(text):
    """發送新消息"""
    url = f"{API_URL}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text}
    resp = requests.post(url, data=data).json()
    return resp.get("result", {}).get("message_id")

def edit_message(message_id, text):
    """編輯已存在的消息"""
    url = f"{API_URL}/editMessageText"
    data = {"chat_id": CHAT_ID, "message_id": message_id, "text": text}
    resp = requests.post(url, data=data).json()
    return resp.get("ok", False)

def stream_print(text, message_id=None, delay=0.5):
    """
    流式輸出文字
    - 先發送初始消息
    - 然後逐步添加字符
    """
    if message_id is None:
        message_id = send_message("")
    
    current_text = ""
    for char in text:
        current_text += char
        edit_message(message_id, current_text + "▌")  # 加cursor效果
        time.sleep(delay)
    
    # 移除cursor
    edit_message(message_id, current_text)
    return message_id

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 stream_output.py <文字>")
        print("例如: python3 stream_output.py 老婆愛老公")
        sys.exit(1)
    
    text = " ".join(sys.argv[1:])
    print(f"開始流式輸出: {text}")
    stream_print(text, delay=0.3)
    print("\n完成!")
