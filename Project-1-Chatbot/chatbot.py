def chatbotrules(data):
    response = {
        'hello': "Hi there! How can I help you?",
        'hi': "Hello! What can I do for you?",
        'hey': "Hey! Good to see you.",
        'how are you': "I'm just a program, but I'm running smoothly!",
        'what is your name': "I'm a rule-based chatbot built for Project 1.",
        'who made you': "I was built as part of a Decode Labs training project.",
        'what can you do': "I can respond to a few basic commands. Try typing 'help' to see them.",
        'help': "You can try: hello, how are you, what is your name, thanks, bye.",
        'thanks': "You're welcome! Happy to help.",
        'thank you': "You're welcome! Happy to help.",
        'sorry': "No worries at all!",
        'good morning': "Good morning! Hope you have a great day ahead.",
        'good night': "Good night! Sleep well.",
        'are you human': "Nope, I'm 100% rule-based logic — no neurons here.",
        'i love you': "That's sweet! I'm just code, but I appreciate it.",
    }
    return response.get(data, "I don't understand. Try typing 'help'.")
