import pyautogui as pag
import requests
#I import  requests to run cURL on ipinfo.io, which will give the user Info on an IP
def ipCurlSearch():
  ipSearch=pag.prompt(text='What IP would you like to search?', title='OSINTSwissKnife IP Searcher', default='')
  url = f'https://ipinfo.io/{ipSearch}/json' #This will be called when I say responses.get
  response = requests.get(url)
  response.raise_for_status() #This will raise an error if the IP is invalid or if any 4xx or 5xx erors
  pag.alert(text=response.json(), title="OSINTSwissKnife IP Searcher Results", button="OK")
   #This will return the JSON data from the curl till I can parse  stuff.

