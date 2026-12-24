def q(text, options, answer, why_fr, why_en):
    """answer is the index of the correct option."""
    return {"q": text, "options": options, "answer": answer, "why": {"fr": why_fr, "en": why_en}}


def text_item(id, title, body, questions):
    return {"id": id, "title": title, "text": body, "questions": questions}


def writing(id, title, task, points, min_words, model):
    return {"id": id, "title": title, "task": task, "points": points, "min_words": min_words, "model": model}


def speaking(id, title, task, phrases):
    return {"id": id, "title": title, "task": task, "phrases": phrases}


def grammar(id, fr, en, explain_fr, explain_en, examples, questions):
    return {"id": id, "title": {"fr": fr, "en": en}, "explain": {"fr": explain_fr, "en": explain_en},
            "examples": examples, "questions": questions}


def vocab(rows):
    return [dict(zip(("de", "fr", "en"), r.split("|"))) for r in rows.strip().splitlines()]
