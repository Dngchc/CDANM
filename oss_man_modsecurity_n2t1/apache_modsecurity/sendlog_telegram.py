import os
import re
import requests
from datetime import datetime
import pytz
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
import logging

LOG_FILE = '/var/log/modsecurity_telegram_log.log'
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format='%(asctime)s - %(message)s')

BOT_TOKEN = 'TOKEN'
CHAT_ID = 'ID'  

MODSEC_LOG_PATH = '/var/log/apache2/modsec_audit.log'
ACCESS_LOG_PATH = '/var/log/apache2/access.log'

TIMEZONE = pytz.timezone('Asia/Ho_Chi_Minh')  

def send_to_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message
    }
    
    try:
        response = requests.post(url, data=payload)
        response_data = response.json()
        
        if response.status_code == 200 and response_data.get("ok"):
            log_message = f"Log sent successfully: {message[:100]}..."  
            logging.info(log_message)  
            print("Log đã được gửi thành công tới Telegram.")
            return True
        else:
            error_message = f"Lỗi khi gửi tin nhắn: {response_data.get('description', 'Không rõ lỗi')}"
            logging.error(error_message)  
            print(f"Lỗi khi gửi tin nhắn: {response_data.get('description', 'Không rõ lỗi')}")
            return False
    except Exception as e:
        error_message = f"Đã xảy ra lỗi khi gửi tin nhắn: {e}"
        logging.error(error_message)  
        print(f"Đã xảy ra lỗi khi gửi tin nhắn: {e}")
        return False

def find_access_log_entry_by_time(log_time):
    """Tìm kiếm log trong access_log dựa trên thời gian"""
    try:
        with open(ACCESS_LOG_PATH, 'r') as f:
            for line in f:
                access_time_match = re.search(r'\[([^\]]+)\]', line)
                if access_time_match:
                    access_time_str = access_time_match.group(1)
                    access_time = datetime.strptime(access_time_str, '%d/%b/%Y:%H:%M:%S %z')
                    if abs((log_time - access_time).total_seconds()) <= 10:  
                        return line.strip()
    except Exception as e:
        logging.error(f"Đã xảy ra lỗi khi đọc file access.log: {e}")
    return None

def split_message(message, max_length=4096):
    """Chia tin nhắn thành các phần nhỏ nếu độ dài vượt quá giới hạn"""
    return [message[i:i+max_length] for i in range(0, len(message), max_length)]

class LogFileHandler(FileSystemEventHandler):
    def __init__(self, modsec_log_path):
        self.modsec_log_path = modsec_log_path
        self.last_size = os.path.getsize(modsec_log_path)

    def on_modified(self, event):
        if event.src_path == self.modsec_log_path:
            current_size = os.path.getsize(self.modsec_log_path)
            if current_size > self.last_size:
                try:
                    with open(self.modsec_log_path, 'r') as f:
                        f.seek(self.last_size)
                        new_log = f.read()
                        if new_log:
                            log_time = self.extract_time_from_modsec(new_log)
                            if log_time:
                                access_log_entry = find_access_log_entry_by_time(log_time)
                                if access_log_entry:
                                    message = f"Log ModSecurity: {new_log}\n\nThông tin từ Access Log: {access_log_entry}"
                                    messages = split_message(message)
                                    for msg in messages:
                                        if send_to_telegram(msg):  
                                            print("Log mới đã được gửi tới Telegram.")
                                        else:
                                            print("Không thể gửi log mới.")
                                else:
                                    print(f"Không tìm thấy yêu cầu trong access_log với thời gian: {log_time}")
                except Exception as e:
                    logging.error(f"Đã xảy ra lỗi khi xử lý file log ModSecurity: {e}")
                self.last_size = current_size

    def extract_time_from_modsec(self, modsec_log):
        """Trích xuất thời gian từ log ModSecurity"""
        try:
            time_match = re.search(r'\[(\d{2}/\w{3}/\d{4}:\d{2}:\d{2}:\d{2})', modsec_log)
            if time_match:
                modsec_time_str = time_match.group(1)
                modsec_time = datetime.strptime(modsec_time_str, '%d/%b/%Y:%H:%M:%S')
                modsec_time = TIMEZONE.localize(modsec_time)
                return modsec_time
        except Exception as e:
            logging.error(f"Đã xảy ra lỗi khi trích xuất thời gian từ log ModSecurity: {e}")
        return None

def monitor_log():
    event_handler = LogFileHandler(MODSEC_LOG_PATH)
    observer = Observer()
    observer.schedule(event_handler, os.path.dirname(MODSEC_LOG_PATH), recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()

if __name__ == '__main__':
    monitor_log()
