from utils.llm import start_chat, get_story

client = start_chat()

story = get_story(
    client,
    "Start a fantasy adventure."
)

print(story)