import random
print("AI Chatbot(type 'bye' to exit)")
responses={
    "hello":["Hello","Hi there!","Hey"],
    "how are you":["I am fine","Doing great!","All good"],
    "name":["I am a Python chatbot.","You can call me AI Bot."],
    "course":["You can learn AI,ML,and Data Science."],
    "python":["Python is great for AI and Machine Learning."]
}
while True:
    user=input("You:").lower()
    if user=="bye":
        print("Bot:Goodbye!")
        break
    found =False
    for key in responses:
        if key in user:
            print("Bot:",random.choice(responses[key]))
            found =True
            break
    if not found:
        print("Bot:Sorry, I don't understand that.")


