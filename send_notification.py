import os
import smtplib
from datetime import date
from email.mime.text import MIMEText

GMAIL_USER = os.environ["GMAIL_USER"]
GMAIL_APP_PASSWORD = os.environ["GMAIL_APP_PASSWORD"]
RECIPIENT_EMAIL = os.environ["RECIPIENT_EMAIL"]

GOUKI_BY_DAY = {1: "1号機", 10: "2号機", 20: "3号機"}

today_obj = date.today()
today = today_obj.strftime("%Y年%m月%d日")
gouki = GOUKI_BY_DAY.get(today_obj.day, "")

subject = f"【通知】本山バイオマス 運転号機変更のお知らせ({gouki})"
body = f"""管理課迫 様

本日 {today} は、本山バイオマス(Volter 40)の運転号機を「{gouki}」に切り替える日です。
運転号機の切り替え作業をお願いいたします。

※このメールは自動送信です(4月〜10月・毎月1日/10日/20日 朝9:00 JST)。
"""

msg = MIMEText(body)
msg["Subject"] = subject
msg["From"] = GMAIL_USER
msg["To"] = RECIPIENT_EMAIL

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
    server.sendmail(GMAIL_USER, [RECIPIENT_EMAIL], msg.as_string())

print("通知メールを送信しました。")
