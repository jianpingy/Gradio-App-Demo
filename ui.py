import gradio as gr
from dotenv import load_dotenv

###For API key setup in the environment
load_dotenv()
# OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')

# Chatbot function for messages style
def respond(message, history):
    return f"User said: {message}"

# Create ChatInterface with messages style
demo = gr.ChatInterface(
    fn=respond,
    type="messages",
    title="Simple Chatbot"
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", share=False) #ALWAYS SET THE SERVER_NAME="0.0.0.0"

