from langchain_core.documents import Document

SAMPLES = [
    # --- Original Posts ---
    Document(
        page_content=(
            "AI should do my dishes so I can make art, not make art while I do the dishes.\n\n"
            "Perfection is boring; human flaws are what make us feel."
        ),
        metadata={"type": "original_post", "category": "ai_art"}
    ),
    Document(
        page_content=(
            "Watched Spider-Man: Brand New Day yesterday and E.V. has been on my mind. "
            "The local setup, wearable interface and almost human-like behaviour are fascinating. "
            "Also, Ned's Spidey Tracker UI was SO cool.\n\n"
            "I wanna build something like this someday. Exams first though :')"
        ),
        metadata={"type": "original_post", "category": "building_tech"}
    ),
    Document(
        page_content='"ai will never have taste"\n\njust wait, bro',
        metadata={"type": "original_post", "category": "ai_opinion"}
    ),
    Document(
        page_content="is prompt engineering still even a thing?",
        metadata={"type": "original_post", "category": "ai_opinion"}
    ),
    Document(
        page_content="you can't really have a strong opinion about AI if you haven't even tried understanding how it works.",
        metadata={"type": "original_post", "category": "ai_opinion"}
    ),
    Document(
        page_content="is it just me or does every new AI launch feel like the biggest thing ever for approximately 48 hours?",
        metadata={"type": "original_post", "category": "ai_humor"}
    ),
    Document(
        page_content=(
            "can i ask a stupid question?\n\n"
            "why don't we submerge GPUs to heat the water to create steam to spin turbines "
            "to genrate electricity to power the GPUs?"
        ),
        metadata={"type": "original_post", "category": "tech_humor"}
    ),
    Document(
        page_content=(
            "I don't think I'll ever get tired of learning random things. "
            "There's just way too much to understand, explore and figure out in this world."
        ),
        metadata={"type": "original_post", "category": "curiosity"}
    ),
    Document(
        page_content="sometimes i wonder if future generations will look back at these debates the same way we look at the early internet.",
        metadata={"type": "original_post", "category": "ai_opinion"}
    ),
    Document(
        page_content="Btw, I genuinely think there'll barely be any AI slop left a year from now. Things are moving way too fast.",
        metadata={"type": "original_post", "category": "ai_opinion"}
    ),

    # --- Reposts ---
    Document(
        page_content=(
            "people think AI is what produces slop.\n\n"
            "but low iq person using AI is what produces slop."
        ),
        metadata={"type": "repost", "category": "ai_opinion"}
    ),
    Document(
        page_content="hot take:\n\nmost anti-ai people know absolutely nothing about ai",
        metadata={"type": "repost", "category": "ai_opinion"}
    ),
    Document(
        page_content="What I create, I remember. What I consume, I forget.",
        metadata={"type": "repost", "category": "building"}
    ),
    Document(
        page_content=(
            'We spent 50 years teaching computers to do exactly what we say, '
            'and now they’re making up facts because we finally taught them to "think."'
        ),
        metadata={"type": "repost", "category": "ai_humor"}
    ),
    Document(
        page_content="But how do atoms create consciousness?",
        metadata={"type": "repost", "category": "philosophy_science"}
    ),
    Document(
        page_content=(
            "“But you didn’t really make it. AI did.”\n\n"
            "The architect didn’t lay the bricks.\n"
            "The director didn’t hold the camera.\n"
            "The CEO didn’t write the code."
        ),
        metadata={"type": "repost", "category": "ai_opinion"}
    ),
    Document(
        page_content=(
            "i love that someone can give years of their life to a piece of software and "
            "leave its source to strangers, as if to say: what i have learned is yours; "
            "may you go further than i ever could."
        ),
        metadata={"type": "repost", "category": "open_source"}
    ),
    Document(
        page_content=(
            "You are not obsessed enough. Isaac Newton had grey hair by age 30. "
            "He stayed in his room for days at a time. He barely ate meals. "
            "He stayed up late working by candle light."
        ),
        metadata={"type": "repost", "category": "mindset"}
    ),
]