import pyautogui as hack
import time
limit=int(input("Enter your limit\n"))
msg=input("Enter your message\n")

time.sleep(5)

i=0
while i <limit:
    hack.typewrite(msg)
    hack.press ('Enter')
    time.sleep(1)
    i+=1