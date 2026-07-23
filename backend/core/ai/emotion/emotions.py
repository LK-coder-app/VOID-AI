from enum import Enum


class Emotion(str, Enum):
    HAPPY = "happy"

    SAD = "sad"

    ANGRY = "angry"

    STRESSED = "stressed"

    EXCITED = "excited"

    CONFUSED = "confused"

    NEUTRAL = "neutral"