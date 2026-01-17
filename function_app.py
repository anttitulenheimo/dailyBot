import azure.functions as func
import logging
import requests
import os

app = func.FunctionApp()

@app.timer_trigger(schedule="0 0 10 * * *", arg_name="myTimer", run_on_startup=False,
              use_monitor=False) 
def DailyBot(myTimer: func.TimerRequest) -> None:
    logging.info('Botti heräsi.')
    
    # 1. Haetaan Webhook-osoite asetuksista
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")

    if webhook_url:
        # 2. Lähetetään viesti
        data = {
            "content": "🚀 Moikka! Täällä Azure-botti testaa yhteyksiä.",
            "username": "Python Botti"
        }
        response = requests.post(webhook_url, json=data)
        logging.info(f"Viesti lähetetty, status: {response.status_code}")
    else:
        logging.error("VIRHE: Webhook URL puuttuu asetuksista!")