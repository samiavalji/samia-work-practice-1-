import chainlit as cl 
 
@cl.on_chat_start
async def start_chat():
    await cl.Message(content="Welcome to SailPoint!!").send()

@cl.on_message
async def handle_message(message: cl.Message):
    user_text = message.content.lower()

    if "access" in user_text:
        reply = "I see you are asking about access requests."
    else:
        reply = "How can I help with SailPoint today?"

    await cl.Message(content=reply).send()

print("this is my practice branch")

