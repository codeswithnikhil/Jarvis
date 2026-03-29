import wishme as w
import command as c
import output_command as out
import input_command as inpu



command_list = {"internet speed" : c.internet_speed,
                "open file" : c.open_file,
                "create file" : c.create_file,
                "delete file" : c.delete_file,
                "last word" : c.last_word,
                "wikipedia" : c.wiki,
                "open youtube" : c.open_youtube,
                "open google" : c.open_google,
                "open chat gpt" : c.open_chatgpt,
                "time" : c.time,
                "date" : c.date,
                "open vs code" : c.vs_code,
                "who are you" : c.who_are_you,
                "how are you" : c.how_are_you,
                "what is your name" : c.what_is_your_name,
                "who invent you" : c.who_invent_you,
                "open calculator" : c.open_calculator,
                "open notepad" : c.open_notepad,
                "open camera" : c.open_camera,
                "open setting" : c.open_setting,
                "open task manager" : c.open_task_manager,
                "shutdown" : c.shutdown,
                "open website" : c.open_website,
                "what is my name" : c.what_is_my_name,  
  
                }



def main():
    w.wish_me()
    if c.is_wifi_connected():
        inpu.speak("Your internet is not connected")
        inpu.speak("Thanks for calling nikhil ai assistant.")
        return        
    while True:
        query = out.take_command()
        c.add_last_command(query)
        found = True
        if query == "":
            continue
        if "quit" in query:
            inpu.speak("Thanks for using Jaarvis AI Assistant made by Nikhil the great programmer bye bye!")
            break
        if "wikipedia" in query:
            c.wiki(query)
            continue
        for key in command_list:
            if key in query:
                command_list[key]()
                found = False
        if found:
            inpu.speak("I not able to answer your command")


main()
        