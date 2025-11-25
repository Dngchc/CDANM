#!/bin/bash
TELEGRAM_TOKEN="TOKEN"
CHAT_ID="ID"
IP="$1"
REASON="$2"
TIME="$3"

MESSAGE="IP bị ban: $IP
Lý do: $REASON
Thời gian: $TIME"

curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" -d chat_id="$CHAT_ID" -d text="$MESSAGE"
