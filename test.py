from main import analyze_sentiment

def test_positive():
    assert analyze_sentiment("I love this")[0] == "Positive"

def test_negative():
    assert analyze_sentiment("I hate this")[0] == "Negative"

def test_neutral():
    assert analyze_sentiment("it's okay")[0] == "Neutral"
