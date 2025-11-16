from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np
from fetcher import fetch_post_data   # <-- import your working insta fetch function

########################################
#   SENTIMENT ANALYSIS SETUP
########################################

MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL)

labels = ["negative", "neutral", "positive"]

def analyze_sentiment(text: str):
    inputs = tokenizer(text, return_tensors="pt", truncation=True)
    outputs = model(**inputs)
    probs = torch.softmax(outputs.logits, dim=1).detach().numpy()[0]
    
    label_id = np.argmax(probs)
    return {
        "text": text,
        "sentiment": labels[label_id],
        "confidence": float(round(probs[label_id], 3))
    }

########################################
#   COMBINED ANALYSIS PIPELINE
########################################

def run_analysis(url: str):
    post_data = fetch_post_data(url)  # Now using REAL Instagram data!

    if not post_data:
        print("❌ Unable to fetch post data.")
        return

    caption = post_data["caption"]
    comments = post_data["comments"]

    print("\n==============================")
    print("📌 CAPTION SENTIMENT")
    print("==============================")
    caption_result = analyze_sentiment(caption)
    print(caption_result)

    print("\n==============================")
    print("💬 COMMENT SENTIMENT")
    print("==============================")

    comment_results = []
    for comment in comments:
        sentiment = analyze_sentiment(comment["text"])
        comment_results.append(sentiment)
        print(sentiment)

    return {
        "caption": caption_result,
        "comments": comment_results
    }

if __name__ == "__main__":
    post_url = input("Enter Instagram Post URL: ")
    results = run_analysis(post_url)
    print("\n\n🎯 FINAL SENTIMENT RESULT OBJECT:")
    print(results)
