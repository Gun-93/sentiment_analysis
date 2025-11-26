import chainlit as cl
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

conversation = []
user_profile = {"name": None, "likes": [], "dislikes": []}
analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(text):
    score = analyzer.polarity_scores(text)["compound"]
    if score > 0.2:
        label = "Positive"
    elif score < -0.2:
        label = "Negative"
    else:
        label = "Neutral"
    return label, score


def update_memory(message):
    lower = message.lower()

    if "my name is" in lower:
        name = lower.split("my name is")[-1].strip().capitalize()
        user_profile["name"] = name
        return f"Nice to meet you, {name}! I will remember your name"

    if "i like" in lower:
        item = lower.split("i like")[-1].strip()
        user_profile["likes"].append(item)
        return f"Cool! I'll remember that you like **{item}** "

    if "i hate" in lower or "i don't like" in lower:
        item = lower.replace("i hate", "").replace("i don't like", "").strip()
        user_profile["dislikes"].append(item)
        return f"Got it — You dislike **{item}** "

    return None


def personalized_response(message):
    msg = message.lower()

    if user_profile["name"]:
        intro = f"{user_profile['name']}, "
    else:
        intro = ""

    if "hello" in msg or "hi" in msg:
        return intro + "Hello! How can I assist you today?"

    elif "what do you know about me" in msg:
        return f"You are {user_profile['name']}, you like {user_profile['likes']} and dislike {user_profile['dislikes']}."

    elif "bye" in msg:
        return intro + "Goodbye! 👋 Have a great day!"

    return intro + "Thanks for sharing. Tell me more."


@cl.on_chat_start
async def start():
    await cl.Message("👋 Hello! I'm your Sentiment Chatbot. Type anything to begin 😊").send()



@cl.on_message
async def main(message: cl.Message):

    user_text = message.content.strip()

    # Check for END command
    if user_text.lower() in ["end", "stop", "finish", "done"]:
        total_score = sum(score for _, _, score in conversation)
        avg = total_score / len(conversation) if conversation else 0

        if avg > 0.2:
            final_sentiment = "Positive 😊"
        elif avg < -0.2:
            final_sentiment = "Negative 😞"
        else:
            final_sentiment = "Neutral 😐"

        summary = "**Final Conversation Summary:**\n\n"
        for msg, label, score in conversation:
            summary += f"➡️ **{msg}** → {label} ({score:.2f})\n"

        summary += f"\n🧾 **Overall Sentiment: {final_sentiment}**\n\n🔒 Conversation Closed."

        await cl.Message(summary).send()
        return  # stops chatbot from replying after summary

    # Normal behavior (if not end command)
    sentiment_label, score = analyze_sentiment(user_text)
    conversation.append((user_text, sentiment_label, score))

    await cl.Message(
        f"🧠 Sentiment: **{sentiment_label} ({score:.2f})**"
    ).send()

    memory_reply = update_memory(user_text)
    if memory_reply:
        await cl.Message(f"💾 {memory_reply}").send()

    bot_reply = personalized_response(user_text)
    await cl.Message(bot_reply).send()


@cl.on_stop
async def final_summary():
    if not conversation:
        return

    total_score = sum(score for _, _, score in conversation)
    avg = total_score / len(conversation)

    if avg > 0.2:
        final_sentiment = "Positive 😊"
    elif avg < -0.2:
        final_sentiment = "Negative 😞"
        final_sentiment = "Neutral 😐"

    summary = "**📌 Final Conversation Summary:**\n\n"
    for msg, label, score in conversation:
        summary += f"➡️ **{msg}** → {label} ({score:.2f})\n"

    summary += f"\n\n🧾 **Overall Sentiment: {final_sentiment}**"

    await cl.Message(summary).send()


