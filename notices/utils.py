import pywhatkit as kit
import time

# 📌 Add your WhatsApp group IDs here
COLLEGE_GROUPS = [
    "Team 2",  # replace with real group ID
    
]

def send_whatsapp_notice(message, groups=None):
    if groups is None:
        groups = COLLEGE_GROUPS

    for group in groups:
        try:
            kit.sendwhatmsg_to_group_instantly(group_id=group, message=message, wait_time=20)
            print(f"✅ Sent to {group}")
            time.sleep(15)
        except Exception as e:
            print(f"❌ Error sending to {group}:", e)