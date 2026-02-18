import requests
import json # this module convert the string to dictionary so we use (json.loads)fun.
import win32com.client as wincom

speak = wincom.Dispatch("SAPI.spVoice")

location = input("Enter the city:")
url = f"https://api.weatherapi.com/v1/current.json?key=fc28c693abb34253938115658251409&q={location}"
r = requests.get(url)
#print(r.text) --> to print the url  data in nonarrenge manner 

weather_dic = json.loads(r.text)# function use to str to dic format.
temperature = weather_dic["current"]["temp_c"] # to mention the specific data in the mix data and store in new var is temperature
print("Tempreature",temperature,"C")


message = f"current tempretuer in {location} is {temperature} degree celsius" # here we store the location and temp both to speak. 
speak.speak(message)