import speech_recognition as sr
import datetime
import webbrowser

recognizer = sr.Recognizer()
print("--Voice Assistant Started")

while True:
    try:
        with sr.Microphone() as source: 
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio).lower()
            print("you said:",command) 

            if "hello" in command: 
                print("hello! How Can I help you?")

            elif "time" in command: 
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                print("Current time:", current_time)

            elif "date" in command: 
                current_date = datetime.datetime.now().strftime("%d-%m-%Y")
                print("Today's Date:", current_date)

            elif "search" in command: 
                query = command.replace("search", "").strip()

                if query: 
                    webbrowser.open("https://www.google.com/search?q=" + query)       
                    print("Searching for:", query)
                else:
                    print("please say something after serch.")
    
            elif "exit" in command or "stop" in command:
                print("Goodbye!")
                break

            else:
                print("Sorry, I don't understance that command.")

    except sr.UnknownValueError: 
        print("Could not understand audio.")

    except sr.RequestError: 
        print("Check your internet connection")
    
    except Exception as e:
        print("Error:",e)