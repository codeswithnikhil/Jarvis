import input_command as inpu
import output_command as out
import os
import wikipedia
import webbrowser as web
import datetime
import socket
import speedtest





def is_wifi_connected():
    try:
        socket.create_connection(("8.8.8.8",53),timeout=3)
        return False
    except OSError:
        return True
    




def internet_speed():
    st = speedtest.Speedtest()
    inpu.speak("Testing downloading speed...")
    download_speed = st.download()/1_000_000
    inpu.speak("Testing uploading speed...")
    upload_speed = st.upload()/1_000_000
    ping = st.results.ping
    inpu.speak(f"Download speed {download_speed:.2f} mbps")
    inpu.speak(f"upload speed {upload_speed:.2f} mbps")
    inpu.speak(f"Ping: {ping} ms")
    



def open_file():
    while True:
        inpu.speak("In which you want to open file")
        place = out.take_command()
        if "documents" in place:
            valid_place = "Documents"
            break
        elif "downloads" in place:
            valid_place = "Downloads"
            break
        elif "music" in place:
            valid_place = "Music"
            break
        elif "pictures" in place:
            valid_place = "Picture"
            break
        elif "videos" in place:
            valid_place = "Videos"
            break
        else:
            inpu.speak("You not give valid name.")
    while True:
        inpu.speak("Tell me file name")
        name = out.take_command()
        if "no" in name:
            inpu.speak("OK I not open any file")
            return
        elif os.path.exists(f"C:\\Users\\91870\\{valid_place}\\{name}"):
            break
        else:
            inpu.speak("File not exist")
    inpu.speak("file openinig")
    file_path = os.path.join(os.path.expanduser("~"),valid_place,name)
    os.startfile(file_path)




def create_file():
    while True:
        inpu.speak("Tell me file name")
        name = out.take_command()
        file_path = os.path.join(os.path.expanduser("~"), "Documents",name)
        if "no" in name:
            inpu.speak("OK I not create any file")
            return
        elif os.path.exists(file_path):
            inpu.speak("This file is already exist")
        else:
            break
    inpu.speak("Creating file")
    file_path = os.path.join(os.environ["USERPROFILE"], "Documents",name)
    with open(file_path, "w") as f:
        inpu.speak("File is create")




def delete_file():
    while True:
        inpu.speak("In which you want to delete file")
        place = out.take_command()
        if "documents" in place:
            valid_place = "Documents"
            break
        elif "downloads" in place:
            valid_place = "Downloads"
            break
        elif "music" in place:
            valid_place = "Music"
            break
        elif "pictures" in place:
            valid_place = "Picture"
            break
        elif "videos" in place:
            valid_place = "Videos"
            break
        else:
            inpu.speak("You not give valid name.")
    while True:
        inpu.speak("Tell me file name")
        name = out.take_command()
        if "no" in name:
            inpu.speak("OK I not open any file")
            return
        elif os.path.exists(f"C:\\Users\\91870\\{valid_place}\\{name}"):
            break
        else:
            inpu.speak("File not exist")
    inpu.speak("file openinig")
    file_path = os.path.join(os.path.expanduser("~"),valid_place,name)
    os.remove(file_path)




def last_word():
    with open("Jarvis.txt","r") as f:
        if f.read() == "":
            inpu.speak("You not tell me any command.")
            return
        inpu.speak("You speak",f.read())



def add_last_command(query):
    with open("Jarvis.txt","w") as f:
        f.write(query)









def wiki(query):
    inpu.speak("Searching wikipedia...")
    query = query.replace("wikipedia","")
    print("Searching...")
    result = wikipedia.summary(query,sentences=2)
    inpu.speak("Accroding to the wikipedia...")
    inpu.speak(result)



def open_youtube():
    inpu.speak("opening youtube...")
    web.open("youtube.com")


def open_google():
    inpu.speak("opening google...")
    web.open("google.com")


def open_chatgpt():
    inpu.speak("opening chatgpt...")
    web.open("chatgpt.com")


def time():
    strtime = ("The time is",datetime.datetime.now().strftime("%H:%M:%S"))
    inpu.speak(strtime)


def date():
    strtime = ("The date is",datetime.datetime.now().strftime("%Y-%m-%d"))
    inpu.speak(strtime)


def vs_code():
    inpu.speak("Opening visual studio code")
    codepath = "C:\\Users\\91870\AppData\\Local\Programs\\Microsoft VS Code\\Code.exe"
    os.startfile(codepath)


def who_are_you():
    inpu.speak("I am Jarvis Ai Assistant.I do your work automatically.I help you in all work for you")


def how_are_you():
    inpu.speak("I am fine.Thanks for asking about me.I hope you are alse fine.")



def what_is_your_name():
    inpu.speak("My name is Jarvis AI Assitant.")


def who_invent_you():
    inpu.speak("I am invented by Nikhil the great programer")


def open_calculator():
    inpu.speak("Opening Calculator")
    os.system("calc")


def open_notepad():
   inpu.speak("Opening notepad")
   os.system("notepad")



def open_camera():
   inpu.speak("Opening camera")
   os.system("start microsoft.windows.camera:")



def open_setting():
   inpu.speak("Opening setting")
   os.system("start ms-settings:")



def open_task_manager():
   inpu.speak("Opening Task manager")
   os.system("taskmgr")


def shutdown():
    while True:
        inpu.speak("What you want to shutdown")
        conformation = out.take_command()
        if "yes" in conformation:
            inpu.speak("shutdownnig")
            os.system("shutdown /s /t 5")
            break
        elif "no" in conformation:
            inpu.speak("Cancled")
            break
        else:
            inpu.speak("I not understand.")



def open_website(query):
    inpu.speak("Tell me the website name")
    site = out.take_command()
    inpu.speak("Opening website")
    web.open(site)



def what_is_my_name():
    inpu.speak("Your name is Nikhil the great programmer.")
