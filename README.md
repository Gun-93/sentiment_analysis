# Sentiment-Based Chatbot (NLP + Chainlit)

This project is a chatbot that performs real-time sentiment analysis on user messages and provides responses based on the conversation.  
It also remembers user details such as name, likes, and dislikes to create personalized replies.

---

## Features

- Sentiment analysis on every user message (Positive / Neutral / Negative)
- Final sentiment summary of the whole conversation
- Memory-based personalization (name, likes, dislikes)
- UI built using Chainlit

---

## Technologies Used

- Python
- Chainlit (chat interface)
- VADER Sentiment Analyzer (NLP)

---

## How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the chatbot:
```bash
chainlit run main.py
```

3. The app will open at:
```bash
http://localhost:8000
```

## How to Use

Type anything to chat

To teach the bot:

My name is ___

I like ___

I hate ___

To end conversation and see final sentiment summary, type:
```bash
end
```

## Files Structure
![](image.png)

## Screenshort
<img width="1913" height="922" alt="image" src="https://github.com/user-attachments/assets/349b3198-4099-457a-8dcb-20bb7e625f40" />
<img width="1913" height="923" alt="image" src="https://github.com/user-attachments/assets/ec08107a-7c38-4628-a535-61cea3975d59" />



## Output Example
```bash
Sentiment: Negative (-0.30)
Nice to meet you, Gun!

output like : Overall Sentiment: Negative 


