import datetime
import input_command as inpu

def wish_me():
    '''It should start at the starting and give respect to the user'''
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        inpu.speak("Good Morning sir")
    elif hour>=12 and hour<18:
        inpu.speak("Good Afternoon sir")
    else:
        inpu.speak("Good Morning sir")
    inpu.speak("I am Jarvis AI Assistant made by Nikhil the great Programmer. please tell me how may I help you.")
