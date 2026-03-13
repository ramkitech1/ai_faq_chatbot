from src.chatbot import FAQChatbot

chatbot = FAQChatbot("dataset/faq.csv")

print("AI FAQ Chatbot")
print("Type 'exit' to quit\n")

while True:

    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    response = chatbot.get_response(question)

    print("Chatbot:", response)