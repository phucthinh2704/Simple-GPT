import solara
from solara.tasks import use_task, Task
import solara.lab as lab
from langchain_ollama.llms import OllamaLLM

manager = solara.reactive([])


def get_old_mess():
    old_mess = []
    for mess in manager.get():
        user_chat = lab.ChatMessage(
            children=[solara.Markdown(md_text=mess["user"])],
            user=True,
        )
        ai_chat = (
            lab.ChatMessage(
                children=[solara.Markdown(md_text=mess["ai"])],
                user=False,
            )
            if mess["ai"]
            else solara.Div()
        )
        old_mess.extend([user_chat, ai_chat])
    return old_mess


@solara.component
def ShowChat(
    message_reactive: solara.Reactive,
    config_model: dict,
):
    chain = config_model["prompt"] | config_model["model"]

    # gọi model AI
    def run_ai():
        if message_reactive.value.strip() == "":
            return "Please enter a message."
        return chain.invoke(message_reactive.value)

    get_ai_chat_response: Task = use_task(run_ai, dependencies=[message_reactive.value])

    old_mess = get_old_mess()

    if get_ai_chat_response.finished:
        ai_text = ""
        if get_ai_chat_response.result is not None:
            ai_text = str(get_ai_chat_response.result.value)

        # chỉ update state 1 lần duy nhất khi có message mới
        if message_reactive.value and (
            not manager.get() or manager.get()[-1]["user"] != message_reactive.value
        ):
            manager.set(manager.get() + [{"user": message_reactive.value, "ai": ai_text}])

        return lab.ChatBox(children=old_mess)

    else:
        return lab.ChatBox(
            children=[
                *old_mess,
                lab.ChatMessage(children=[message_reactive.value], user=True),
                solara.ProgressLinear(value=get_ai_chat_response.progress),
            ]
        )
