import speech_recognition as sr
import pyttsx3



def speak(audio):
    '''This progarm speak to the user.'''
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty("voice",voices[1].id)
    engine.say(audio)
    engine.runAndWait()