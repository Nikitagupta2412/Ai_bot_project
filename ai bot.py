import datetime
import time
hour = datetime.datetime.now().hour
if 5 <= hour < 12:
    print("Good morning babuuuu 🌅🌟☀️🤗")
elif 12 <= hour < 17:
    print("Good afternoonnnn babuuuu 😎☀️🌞🕶️⛅️")
elif 17<= hour < 21:
    print("Good evening babuu 🌇")
else:
    print("good night babuuu 😴🌟🌙🌚🌙✨⭐️")

print("welcome to your chatbot")
print("Hii your cutie 😘 is here , Type bye 👋 to exit from program")

# chatbot memory creation [dictionary of responses]
responses = {
    "hello":"hi 👋 , welcome 🤗 how can i help you 😣 ?",
    "how are you":"I am fine 🌟 . Thank you 🤩 cutieee..",
    "who are you":"Meee 🤗 .. your cutiee 🙂 smart chatbott ",
    "motivate me":"keep goinn babbyyyyy ✨ you are the best 🫶 and you are hellaa gorgeousss 🫠 . dont jusss lookk baaackkk 🫶  and keepp goinnn ",
    "happy":"greatt too hearr thattt 🌟",
    "bye":"gooodbyyee babuu and keep learniinnnn ⭐️",
    "bot can you tell me future of mine":"yyesss you will be the happiest 😘 in your entire bloodline , damnnnnn fuckkk bitchhh 😎 you goooooo ",
}
def getresponseofbot(userquestion):
    userquestion=userquestion.lower()
    for i in responses:
        if i in userquestion:
            return(responses[i])
        
    return "not found anyy resultssss"

while True:
    userinput=input("pls askk yourr quesssnnn 🤔💭💬🤔")
    reply= getresponseofbot(userinput)
    print("Bot Response:" , reply)

    if "bye" in userinput.lower():
       break
