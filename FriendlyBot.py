# Simple Python Chatbot

def chatbot():
    print("Chatbot: Hi there! I'm your friendly chatbot. Type 'exit' to end the chat.")
   
    while True:
        user_input = input("You: ").lower()  # Get user input and convert it to lowercase
       
        # Exit condition
        if user_input == "exit":
            print("Chatbot: Goodbye! Have a great day!")
            break
       
        # Basic responses
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm doing fine. How about you?")
        elif "your name" in user_input:
            print("Chatbot: I'm a simple chatbot created in Python. What's your name?")
           
           
# Asking about the time
        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {current_time}.")

  # Asking about the weather
        elif "weather" in user_input:
            print("Chatbot: I can't check the weather right now, but you can try a weather app!")


# Asking about programming
        elif "python" in user_input or "programming" in user_input:
            print("Chatbot: Python is a great programming language! Do you need help with something specific?")

 # Asking for jokes
        elif "joke" in user_input:
            print("Chatbot: Why don't programmers like nature? It has too many bugs!")



# Asking for hobbies
        elif "your hobby" in user_input or "what do you do for fun" in user_input:
            print("Chatbot: I enjoy chatting with people like you! What about you?")
       
        elif "why need helmet" in user_input:
            print("Chatbot: Helmets protect your head during accidents and are essential for safety.")

       
        elif "seven wonders of the world" in user_input:
            print("Chatbot: The Seven Wonders of the Modern World are:\n1. Great Wall of China\n2. Petra (Jordan)\n3. Christ the Redeemer (Brazil)\n4. Machu Picchu (Peru)\n5. Chichen Itza (Mexico)\n6. Roman Colosseum (Italy)\n7. Taj Mahal (India)")
       
        elif "how many days are in a year" in user_input:
            print("Chatbot: There are 365 days in a year, or 366 in a leap year.")

        # Creative and Fun
        elif "write a short story" in user_input and "cat" in user_input:
            print("Chatbot: Once upon a time, Luna the cat found a spaceship and went to space. She discovered milk rivers on a faraway planet and made friends with alien mice. She returned home a hero!")
       
        elif "give me a random fact" in user_input:
            print("Chatbot: Did you know that honey never spoils? Archaeologists have found pots of honey in ancient tombs that are over 3,000 years old and still edible!")
       
        elif "suggest a movie to watch" in user_input:
            print("Chatbot: How about watching 'Interstellar' for an epic space adventure, or 'The Lion King' for a heartwarming classic?")

        # Utility
        elif "set a timer for 10 minutes" in user_input:
            print("Chatbot: I can't set timers directly, but you can use the clock app on your device!")
       
        elif "translate 'hello' to hindi" in user_input:
            print("Chatbot: 'Hello' in Hindi is 'नमस्ते' (Namaste).")
       
        elif "find restaurants near me" in user_input:
            print("Chatbot: I can't access your location, but you can use apps like Google Maps or Zomato.")
       
        elif "directions to the nearest library" in user_input:
            print("Chatbot: Try searching 'nearest library' on Google Maps for directions.")

        # Educational & Learning
        elif "explain the concept of gravity" in user_input:
            print("Chatbot: Gravity is a force that pulls objects toward each other. It's why things fall to the ground and why planets orbit stars.")
       
        elif "teach me how to bake a cake" in user_input:
            print("Chatbot: Here's a simple recipe:\n1. Mix 2 cups of flour, 1.5 cups sugar, 1 cup milk, 2 eggs, and 1 tsp vanilla.\n2. Pour into a greased pan.\n3. Bake at 350°F (175°C) for 30-35 minutes.")
       
        elif "different types of clouds" in user_input:
            print("Chatbot: Clouds are classified into:\n1. Cirrus (thin and wispy)\n2. Cumulus (fluffy and white)\n3. Stratus (layered)\n4. Nimbus (rain-bearing).")
       
        elif "quiz me on indian history" in user_input:
            print("Chatbot: Here's a question: Who was the first Prime Minister of India?\nA) Jawaharlal Nehru\nB) Mahatma Gandhi\nC) Sardar Patel\nD) Subhas Chandra Bose\n(Answer: A) Jawaharlal Nehru)")

        elif "thank you" in user_input or "thanks" in user_input:
            print("Chatbot: You're welcome!")
        else:
            print("Chatbot: I'm sorry, I don't understand that. Can you rephrase?")

# Run the chatbot
chatbot()