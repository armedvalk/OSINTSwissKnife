import pyautogui as pag
import IPSearch
import UsernameEmailsearch
#These imports help the user select what OSINT he  wants to do
def userSelection():
  userMenu =  pag.confirm(text='What OSINT would you like to do?', title='OSINT Menu', buttons=    ['Social Searching','Email and Password Intelligence','News Monitoring','Geolocation','Reverse DNS','IP Address Search','Phone Search','Exit'])
#Space for spaceness
if userMenu == "IP Address Search":
     IPSearch.ipCurlSearch()
   elif userMenu=="Exit":
     pag.alert(text="Thank you for using OSINTSwissKnife", title="OSINTSwissKnife", button="OK")
   elif userMenu== 'Email and Password Intelligence':
     UsernameEmailsearch.searchSelection()
def main():
   userSelection()




          
         


             
             
             
             





                                 

