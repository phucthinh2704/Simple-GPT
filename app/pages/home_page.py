import solara
import solara.lab as lab
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
from app.components import ShowChat

template = """Question: {question}

Answer: Let's think step by step."""

prompt = ChatPromptTemplate.from_template(template)

model = OllamaLLM(model="llama3.1:8b")

message = solara.reactive("")
list_messages_user = solara.reactive([])
list_messages_chatbox = solara.reactive([])


def send_message(mess: str):
    message.set(mess)
    list_messages_user.set(list_messages_user.get() + [mess])
    print(f"Message sent: {message.value}, {list_messages_user.value}")


@solara.component
def HomePage():
    with solara.Div(
        style={"display": "flex", "flexDirection": "column", "height": "100vh"}
    ) as container:
        with solara.Div(
            style={
                "height": "70%",
                "border-bottom": "1px solid black",
                "border-radius": "4px",
                "shadow": "0 2px 4px rgba(0, 0, 0, 0.1)",
                "overflow-y": "auto",
            }
        ) as show_chat:
            ShowChat(
                message_reactive=message,
                config_model={"model": model, "prompt": prompt},
            )
        with solara.Div(
            style={
                "border-radius": "4px",
                "shadow": "0 2px 4px rgba(0, 0, 0, 0.1)",
                "overflow-y": "auto",
                "margin-top": "24px",
            }
        ) as chat_box:
            lab.ChatInput(send_callback=send_message)
