from datetime import date, timedelta
import requests
import os
tomorrow = date.today() + timedelta(days=1)
WEBHOOK = os.environ["DISCORD_WEBHOOK"]
apikey = os.environ["CWA_API_KEY"]
URL = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
params={
    "Authorization": apikey,
    "format": "JSON",
    "locationName": "臺北市",
    "timeFrom":f"{tomorrow}T06:00:00",
    "timeTo":f"{tomorrow}T18:00:00",
    }
r = requests.get(URL, params=params, timeout=15)
print(r.status_code, r.text)
print("=====")
print(r.raise_for_status())
r = r.json()

Wx = "天氣現象:"+r["records"]["location"][0]["weatherElement"][0]["time"][0]["parameter"]["parameterName"]
Pop = "降雨機率:"+r["records"]["location"][0]["weatherElement"][1]["time"][0]["parameter"]["parameterName"]+"%"
CI = "舒適度:"+r["records"]["location"][0]["weatherElement"][3]["time"][0]["parameter"]["parameterName"]
MinT = "最低溫:"+r["records"]["location"][0]["weatherElement"][2]["time"][0]["parameter"]["parameterName"]+"°C"
MaxT = "最高溫:"+r["records"]["location"][0]["weatherElement"][4]["time"][0]["parameter"]["parameterName"]+"°C"
msg = f"{Wx}\n{Pop}\n{CI}\n{MinT}\n{MaxT}"
embed = {
    "title": f"======{tomorrow}臺北市天氣預報======",
    "description": msg,
    "color": 0x5865F2
}

requests.post(WEBHOOK, json={"embeds": [embed]})
