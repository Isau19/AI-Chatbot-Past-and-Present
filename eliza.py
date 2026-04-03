from nltk.chat.util import Chat, reflections

# Define a new set of rules
custom_pairs = [
    (r"hi|hello|hey", ["Hello! How are you feeling today?", "Hi there, what’s on your mind?"]),
    (r"my name is (.*)", ["Nice to meet you, %1. Do you enjoy studying AI?"]),
    (r"i am (.*)", ["Why do you say you are %1?", "How long have you been %1?"]),
    (r"i feel (.*)", ["What makes you feel %1?", "Do you often feel %1?"]),
    (r"because (.*)", ["Is that the only reason?", "What other factors contribute to that?"]),
    (r"i like (.*)", ["What do you enjoy most about %1?", "Why do you like %1?"]),
    (r"my hobby (.*)", ["Tell me more about your hobbies.", "How does your friends influence you?"]),
    (r"i am tired", ["Rest is important. Have you been sleeping well?", "Maybe a short break would help."]),
    (r"quit", ["Goodbye! Take care and keep learning."])
]

# Create chatbot instance
custom_eliza = Chat(custom_pairs, reflections)

def get_eliza_response(user_input: str) -> str:
    return custom_eliza.respond(user_input)

if __name__ == "__main__":
    print("Custom ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    custom_eliza.converse()

