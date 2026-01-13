from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_text(user_text):
    text = user_text.lower()
    sentiment = analyzer.polarity_scores(text)
    panic_score = abs(sentiment['compound'])

    emergency_words = ["fire", "blood", "ambulance", "police", "attack", "gun"]
    
    risk_score = 0
    for word in emergency_words:
        if word in text: risk_score += 10

    if risk_score >= 10 or panic_score > 0.6:
        return {"status": "EMERGENCY", "action": "Calling 911"}
    elif risk_score >= 5 or panic_score > 0.3:
        return {"status": "WARNING", "action": "Sending Location"}
    else:
        return {"status": "NORMAL", "action": "Monitoring"}