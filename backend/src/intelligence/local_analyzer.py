from __future__ import annotations
import re
from collections import Counter

STOPWORDS = {"و", "در", "به", "از", "که", "این", "آن", "را", "با", "برای", "یک", "های", "می", "شود", "است", "هست", "بود", "شد", "تا", "بر", "اما", "یا", "هم", "اگر", "ما", "شما", "من", "آنها", "روی", "بعد", "قبل", "باید", "خواهد", "کرد", "کنیم", "کنند", "داریم", "دارند"}
DECISION_MARKERS = ("تصمیم گرفتیم", "تصویب شد", "به تصویب رسید", "قرار شد", "توافق شد", "مصوب شد")
ACTION_MARKERS = ("پیگیری کند", "انجام دهد", "ارسال کند", "تهیه کند", "بررسی کند", "مسئولیت", "موظف شد", "باید انجام")


def analyze_transcript(text: str) -> dict:
    """Extractive local analysis; does not invent details absent from transcript."""
    sentences = [part.strip() for part in re.split(r"(?<=[.!؟?])\s+|\n+", text) if part.strip()]
    if not sentences:
        return {"summary": "", "key_topics": [], "decisions": [], "action_items": [], "keywords": []}
    tokenized = [re.findall(r"[\w\u0600-\u06FF]+", sentence.lower()) for sentence in sentences]
    frequencies = Counter(word for words in tokenized for word in words if len(word) > 2 and word not in STOPWORDS)
    scores = [(sum(frequencies[word] for word in words) / max(len(words), 1), index) for index, words in enumerate(tokenized)]
    count = min(5, max(1, round(len(sentences) * 0.25)))
    selected = sorted(index for _, index in sorted(scores, reverse=True)[:count])
    decisions = [sentence for sentence in sentences if any(marker in sentence for marker in DECISION_MARKERS)]
    actions = [sentence for sentence in sentences if any(marker in sentence for marker in ACTION_MARKERS)]
    keywords = [word for word, _ in frequencies.most_common(12)]
    return {"summary": " ".join(sentences[index] for index in selected), "key_topics": keywords[:8], "decisions": decisions, "action_items": [{"description": item, "assignee": None, "deadline": None} for item in actions], "keywords": keywords}
