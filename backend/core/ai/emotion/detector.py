from .emotions import Emotion


class EmotionDetector:
    """
    Detects the emotional tone of the user's message.
    """

    def detect(
        self,
        message: str,
    ) -> Emotion:

        text = message.lower()

        happy = [
            "happy",
            "great",
            "awesome",
            "good",
            "excellent",
            "love",
            "thanks",
            "thank you",
        ]

        sad = [
            "sad",
            "cry",
            "lonely",
            "depressed",
            "hurt",
        ]

        angry = [
            "angry",
            "hate",
            "stupid",
            "idiot",
            "annoying",
        ]

        stressed = [
            "stress",
            "worried",
            "anxious",
            "panic",
            "overwhelmed",
        ]

        excited = [
            "wow",
            "excited",
            "amazing",
            "finally",
            "can't wait",
        ]

        confused = [
            "confused",
            "don't understand",
            "not sure",
            "help",
            "why isn't",
        ]

        if any(word in text for word in happy):
            return Emotion.HAPPY

        if any(word in text for word in sad):
            return Emotion.SAD

        if any(word in text for word in angry):
            return Emotion.ANGRY

        if any(word in text for word in stressed):
            return Emotion.STRESSED

        if any(word in text for word in excited):
            return Emotion.EXCITED

        if any(word in text for word in confused):
            return Emotion.CONFUSED

        return Emotion.NEUTRAL