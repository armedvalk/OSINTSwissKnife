
#I import this to parse the curl results.
import haveibeenpwnd  as  hibp
#import dearpygui as dpg
import pyautogui as pag
#these are basic imports for the program
def passwordSearch():
  passreturn =pag.prompt(text="What username would you like to search?", title="OSINTSwissKnife Password Searcher", default="john-doe")
  return(hibp.check_password(passreturn))

def emailSearch():
  email = pag.prompt(text="What email would you like to search?", title="OSINTSwissKnife Email Searcher", default="johndoe@example.com")
  emailreturn = hibp.check_email(email)
  pag.alert(text=emailreturn, title="OSINTSwissKnife Email Searcher Results", button="OK")
  
def searchSelection():
  init=pag.confirm("What would you like to search?", "OSINTSwissKnife", buttons=["Email","Password","Exit"])
  if init=="Email":
    emailSearch()
  elif init=="Password":
    passwordSearch()
