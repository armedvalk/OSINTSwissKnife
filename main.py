import pyautogui as pag
import IPSearch
#These imports help the user select what OSINT he  wants to do
def userSelection():
  userMenu=pag.confirm(text='What OSINT would you like to do?', title='OSINT Menu', buttons=    ['Social Searching','Email Intelligence','News Monitoring','Geolocation','Reverse DNS','IP Address Search','Phone Search','Exit'])
   if userMenu=="IP Address Search":
     IPSearch.ipCurlSearch()
   elif userMenu="Exit":
     pag.alert(text="Thank you for using OSINTSwissKnife", title="OSINTSwissKnife", button="OK")  
     

def main():
   userSelection()