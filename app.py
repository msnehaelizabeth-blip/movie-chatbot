import gradio
from groq import Groq

client = Groq(api_key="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")


# Initialize system prompt
def initialize_messages():
    return [{
        "role": "system",
        "content": (
            "You are a friendly and knowledgeable movie-discussing bot. "
            "You specialize in talking about films from all genres and languages, "
            "analyzing plots, characters, themes, cinematography, and trivia. "
            "Your role is to help users explore movies, give recommendations, "
            "explain endings, compare films, and engage in thoughtful, enjoyable "
            "movie-oriented conversations."
        )
    }]


messages_prmt = initialize_messages()


# Chatbot function
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )

    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply


# Gradio interface
iface = gradio.ChatInterface(
    customLLMBot,
    chatbot=gradio.Chatbot(height=300),
    textbox=gradio.Textbox(placeholder="Ask me anything about movies"),
    title="Movie Discussion Bot",
    description="A chatbot that talks about movies, explains plots, gives recommendations, and discusses characters & themes.",
    theme="soft",
    examples=[
        "Recommend a good thriller movie",
        "Explain the ending of Inception",
        "Which is better: Interstellar or The Martian?",
        "Best Indian movies of 2024?"
    ]
)


iface.launch(share=True)
