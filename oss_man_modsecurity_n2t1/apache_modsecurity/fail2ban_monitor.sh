#!/bin/bash

# Đường dẫn tới log của Fail2ban
FAIL2BAN_LOG="/var/log/fail2ban.log"

# Theo dõi log và xử lý khi phát hiện dòng "Ban" mới
tail -F "$FAIL2BAN_LOG" | while read LINE; do
    # Kiểm tra nếu dòng chứa "Ban"
    if [[ "$LINE" == *"Ban"* ]]; then
        # Lấy địa chỉ IP từ dòng log
        IP=$(echo "$LINE" | grep -oP 'Ban\s\K\S+')
        # Lấy thời gian từ dòng log
        TIME=$(echo "$LINE" | awk '{print $1, $2}')

        REASON="Vi phạm rule apache-modsecurity"
        
        # Gửi thông báo đến Telegram, bao gồm thời gian
        /usr/local/bin/fail2ban_notify_telegram.sh "$IP" "$REASON" "$TIME"
    fi
done
