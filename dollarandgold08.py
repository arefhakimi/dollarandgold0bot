import requests
import os


#-----------Telegram Chat_ID and Token --------------
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
API_URL = os.getenv("API_URL")

tel_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
#----------------------------------------------------------------------
#--------------- Functions ------------------------------------
def send_message(txt):
    requests.post(tel_url, data={"chat_id": CHAT_ID, "text": txt})
#------------------***********--------------------------------
def get_bonbast_data():
    r = requests.get(API_URL).json()["result"]
    gold_price = r["gold"]["gram"]
    dollar_price = 1
    for item in r["currencies"]:
        if item["code"] == "USD":
            dollar_price = item["sell"]
        break
    dollar_price2 = int(dollar_price)
    dollar_price3 = format(dollar_price2, ",")       
    txt = " 💰 " + gold_price + "         💵 " + dollar_price3
    
    return txt
#------------------------------------------------------------------------
text = get_bonbast_data()
send_message(text)