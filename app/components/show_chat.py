import solara
from solara.tasks import use_task, Task
import solara.lab as lab
from langchain_ollama.llms import OllamaLLM

manager = solara.reactive([])


@solara.component
def get_ai_chat(chain: OllamaLLM, current_mes: str):
    print(f"Current message: {current_mes}")
    if current_mes == "":
        manager.set(
            manager.get() + [{"user": current_mes, "ai": "Please enter a message."}]
        )
        return lab.ChatMessage(
            children=[solara.Markdown(md_text="Please enter a message.")], user=False
        )
    ai_mess = chain.invoke(current_mes)
    manager.set(manager.get() + [{"user": current_mes, "ai": ai_mess}])
    return lab.ChatMessage(children=[solara.Markdown(md_text=ai_mess)], user=False)


def get_old_mess():
    old_mess = []
    for mess in manager.get():
        user_chat = lab.ChatMessage(
            children=[
                solara.Markdown(md_text=mess["user"]),
            ],
            user=True,
        )
        ai_chat = (
            lab.ChatMessage(
                children=[
                    solara.Markdown(md_text=mess["ai"]),
                ],
                user=False,
            )
            if mess["ai"] != ""
            else solara.Div()
        )
        old_mess.extend([user_chat, ai_chat])
    return old_mess


@solara.component
def ShowChat(
    message_reactive: solara.Reactive,
    config_model: dict,
    list_messages_user_reactive: solara.Reactive = None,
    list_messages_chatbox_reactive: solara.Reactive = None,
):
    chain = config_model["prompt"] | config_model["model"]
    get_ai_chat_response: Task = use_task(
        lambda: get_ai_chat(chain=chain, current_mes=message_reactive.value),
        dependencies=[message_reactive.value],
    )
    if get_ai_chat_response.finished:
        print("Finisheddd")
    else:
        print("Pending...")
    # if get_ai_chat_response.finished:
    #     print("Finisheddd")
    #     with lab.ChatBox() as chat_box:
    #         for mess in manager.get():
    #             lab.ChatMessage(
    #                 children=[solara.Markdown(md_text=mess["user"])], user=True
    #             )
    #             lab.ChatMessage(
    #                 children=[solara.Markdown(md_text=mess["ai"])], user=False
    #             )
    #     return chat_box
    # if get_ai_chat_response.pending:
        with lab.ChatBox() as chat_box:
            for mess in manager.get():
                lab.ChatMessage(
                    children=[solara.Markdown(md_text=mess["user"])], user=True
                )
                lab.ChatMessage(
                    children=[solara.Markdown(md_text=mess["ai"])], user=False
                )
        chat_box.add_children([lab.ChatMessage(children=[message_reactive.value], user=True)])
        return chat_box
