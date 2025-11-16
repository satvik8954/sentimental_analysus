from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np

# Load sentiment model
MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"

tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL)

labels = ["negative", "neutral", "positive"]

def analyze_sentiment(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True)
    outputs = model(**inputs)

    scores = outputs.logits[0].detach().numpy()
    probs = torch.softmax(torch.tensor(scores), dim=0).numpy()

    label_id = np.argmax(probs)
    sentiment = labels[label_id]
    confidence = float(probs[label_id])

    return {
        "text": text,
        "sentiment": sentiment,
        "confidence": round(confidence, 3)
    }

# ===== TEST ON SAMPLE POST DATA =====

test_posts = [
    {
        "caption": "Finally graduated! 🎓 Hard work really pays off. Couldn’t have done it without my friends and family ❤️",
        "comments": [
            "So proud of you!! 🥳",
            "Congrats champ, you earned it 👏",
            "Lucky, my exams are still going 😩",
            "You’re an inspiration 🔥",
            "Great, now go get a job 😂"
        ]
    }
]

# Run the model
for post in test_posts:
    print("\n==========================")
    print("📸 CAPTION:")
    cap_result = analyze_sentiment(post["caption"])
    print(cap_result)

    print("\n💬 COMMENTS:")
    for c in post["comments"]:
        result = analyze_sentiment(c)
        print(result)
