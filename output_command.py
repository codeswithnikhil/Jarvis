import speech_recognition as sr
import input_command as inpu




def take_command():
    '''It takes microphone input from the user and return string output'''
    r = sr.Recognizer()
    r.energy_threshold = 300
    with sr.Microphone(device_index=1) as sourse:
        print("Listening...")
        r.pause_threshold = 0.8
        r.adjust_for_ambient_noise(sourse, duration=0.5)
        audio = r.listen(sourse)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio)
        print(f"You said: {query}")
    except sr.UnknownValueError:
        inpu.speak("Could not understand audio.")
        return ""
    except sr.RequestError:
        inpu.speak("Google API error: ",e)
        return ""
    except Exception as e:
        print(e)
        inpu.speak("Say that again please....")
        return ""
    return query.lower()

