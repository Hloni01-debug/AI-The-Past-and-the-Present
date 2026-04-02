from nltk.chat.util import Chat, reflections

pairs = [
    (r"Hi|Hello",
     ["Hello! How can I assist you today?"]),

    (r"My name is (.*)",
     ["Nice to meet you %1! How are you feeling today?"]),

    (r"I feel (.*)",
     ["Why do you feel %1?",
      "What made you feel %1?"]),

    (r"I am stressed",
     ["Is your stress related to academics or personal issues?",
      "What is causing your stress?"]),

    (r"Because (.*)",
     ["Is that the main reason?",
      "How long has this been affecting you?"]),

    (r"My exams are hard",
     ["Which subject is the most difficult?",
      "How are you preparing for your exams?"]),

    (r"I am tired",
     ["Are you getting enough rest?",
      "What has been draining your energy?"]),

    (r"My friend (.*)",
     ["Tell me more about your friend.",
      "Do they support you when you're stressed?"]),

    (r"(.*) mother (.*)",
     ["Tell me more about your mother.",
      "How is your relationship with your mother?"]),

    (r"(.*)",
     ["Tell me more about that.",
      "Why do you say that?",
      "How does that make you feel?"]),

    (r"quit",
     ["Goodbye! Take care."])
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Run chatbot
if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    chatbot.converse()

def get_eliza_response(user_input: str) -> str:
    return chatbot.respond(user_input)
    
