from huggingface_hub import InferenceClient
import os

HF_API_KEY = os.getenv("HF_API_KEY")
client = InferenceClient(token=HF_API_KEY)

def get_bot_response(user_input, history=None):
    if history is None:
        history = []

    history.append({"role": "user", "content": user_input})

    response = client.chat_completion(
        model="mistralai/Mistral-7B-Instruct-v0.3",
        messages=history,
        max_tokens=200
    )

    bot_reply = response.choices[0].message["content"]

    # Remove the special token if present
    bot_reply = bot_reply.replace("</|im_end|>", "").strip()

    history.append({"role": "assistant", "content": bot_reply})

    return bot_reply, history

    history.append({"role": "user", "content": user_input})

    response = client.chat_completion(
        model="mistralai/Mistral-7B-Instruct-v0.3",
        messages=history,
        max_tokens=200
    )

    bot_reply = response.choices[0].message["content"]
    history.append({"role": "assistant", "content": bot_reply})

    return bot_reply, history
