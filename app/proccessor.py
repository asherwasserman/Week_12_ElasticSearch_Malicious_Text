from nltk.sentiment.vader import SentimentIntensityAnalyzer

class Processor:

    @staticmethod
    def text_sentiment(text):
        score = SentimentIntensityAnalyzer().polarity_scores(text)
        score = score["compound"]
        if 0.5 < score < 1:
            return "positive"
        elif -0.5 < score < 0.5:
            return "Neutral"
        elif -1 < score < -0.5:
            return "negative"
        else:
            return "Invalid value"

    @staticmethod
    def find_weapons(weapons_list, text):
        weapons_detected = ""
        text_list = text.split(" ")
        for i in text_list:
            if i in weapons_list:
                weapons_detected += i + " "
        return weapons_detected

