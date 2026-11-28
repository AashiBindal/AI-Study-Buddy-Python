#  AI-Study-Buddy-Python
import datetime
import time 

name = input('welcome ! enter your name .. ')
presentTime = datetime.datetime.now().hour

if 4 <= presentTime <= 11 :
    print("good morning , " ,name ,"!")
elif 12 <= presentTime <= 17 :
    print("good afternoon , " ,name ,"!")
elif 18 <= presentTime <= 20 :
    print("good evening , " ,name, "!")
else :
    print("its to late bro , lets sleep")
  


print(" WELCOME TO YOUR CHATBOT !! ")
print("You can ask me basic question , Type 'bye' to exit from the bot ")

# chatbot memory creation [dictionary of responses]

response = {
    'hello' : 'hi , welcome . how can i help you ?',
    'how are you':'i am fine . thank you for asking ! ',
    'who are you ?': 'i am smart ai chatbot !',
    'motivate me' : 'keep going. every bug of your project makes you better devloper , just do your best!! ',
    'happy': 'great to hear that ',
    'sad': 'dont worry. every bad day will pass. stay strong!',   
    'i failed': 'failure is a part of learning. learn from your mistakes and try again!',
    'exam tips': 'manage your time, practice previous year questions and revise important topics.'
}

# fun to get response from chatbot

def get_response(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in response:
        if eachKey in userQuestion:
            return response[eachKey]
    else :
        return 'i have no idea about it , im still in learning phase !!'    

while  True :
    #take user input 
    user_input = input('please ask your question !! ')

    reply = get_response(user_input)
    print("bot response : " , reply)

    if 'bye' in user_input.lower() :
     print("goodbue ,visit again !! ")
     break 



































