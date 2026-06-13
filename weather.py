import requests
import json
import win32com.client as wincom

speak = wincom.Dispatch("SAPI.spVoice")

while True:
    location = input("Enter the city (or type 'exit' to quit): ")
    if location.lower() == "exit":
        print("Exiting program...")
        break

    url = f"https://api.weatherapi.com/v1/current.json?key=fc28c693abb34253938115658251409&q={location}"
    r = requests.get(url)

    # Convert JSON string to dictionary
    weather_dic = json.loads(r.text)

    # Extract temperature
    temperature = weather_dic["current"]["temp_c"]
    print("Temperature:", temperature, "°C")

    # Speak the message
    message = f"Current temperature in {location} is {temperature} degree Celsius"
    speak.Speak(message)
