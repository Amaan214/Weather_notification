import requests
import smtplib

LONGITUDE = 77.272716
LATITUDE = 28.639562
API_KEY = "d99bf83f3ff030ba11b7c3f2ee86f4eb"

me_email = "mnakhtar81@gmail.com"
passwd = "ujtf cyxf wijr krkp"

parameter = {
    "lat": LATITUDE,
    "lon": LONGITUDE,
    "appid": API_KEY,
    "cnt":4,
}
connection = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameter)
connection.raise_for_status()
weather = connection.json()
# print(weather)
# weather_code = weather["list"][0]["weather"][0]["id"]
will_rail = False
for w_id in weather["list"]:
    weather_id = w_id["weather"][0]
    if weather_id["id"] < 700:
        will_rail = True
if will_rail:
    cnnct = smtplib.SMTP("smtp.gmail.com")
    cnnct.starttls()
    cnnct.login(user=me_email, password=passwd)
    cnnct.sendmail(
        from_addr=me_email,
        to_addrs=me_email,
        msg="Subject: Weather Alert!\n\nIt's going to rain.Remember to bring your umbrella."
    )