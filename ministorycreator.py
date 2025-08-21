import random

templates = {
    "adventure": """Once upon a time, there was a brave [character_age]-year-old [character_name] who lived in a faraway land. [character_name] set out on a long journey to [place_name] to search for meaning. During the journey, [character_name] found a curious object called [object_name]. This object made [character_name] think about life: what if they [event_name]? What really matters? In the end, [character_name] solved the secrets of [place_name] and realized that titles like 'lawyer' or 'engineer' are just labels. Living with a good heart was the real work. In the end, they learned that being brave enough to find yourself is the greatest strength.""",

    "comedy": """A [character_age]-year-old [character_name] woke up one day in a strange place called [place_name]. Looking around, [character_name] realized everything was unfair and weird. For example, what could be more nonsensical than an object called [object_name] appearing during their overthinking time in bed — and then starting to tell jokes? Later, [character_name] joined a ridiculous competition called 'life', where even if you [event_name], nothing really changes. Somehow, [character_name] won and became the president. Logical? In [place_name], sure. Now they are waiting for your votes! Ciao!""",

    "mystery": """A [character_age]-year-old [character_name] started working like a detective to find [person_name], who disappeared in a mysterious place called [place_name]. The first clue was an object found in a strange way: the [object_name]. This object led [character_name] to a dark place called Black Lilium. There, they found themselves tied to “[event_name]”. Unexpected secrets emerged, and the truth behind [person_name]'s diary was revealed. A note read: “The person you seek is lost within yourself.”""",

    "scifi": """In the year [future_year], a [character_age]-year-old [character_name] navigated the neon-lit streets of [place_name] — familiar, yet not as they knew. While searching for the lost [object_name], a sudden “[event_name]” revealed a hidden truth about [person_name], one that could reshape the fate of a so-called just galactic order. As [character_name] uncovered the secret, they faced opposition from their own mirror. Ultimately, [character_name] chose the future — and decided to be the one writing these codes for you!""",

    "fantasy": """In the realm of [place_name], amidst whispering ancient forests and towering mountains, a brave [character_age]-year-old [character_name], a descendant of the sun, sought the legendary [object_name] — the key to the lost power of an ancient empire. Then the truth rose, and the sorcerer’s heir appeared. [character_name] stood firm — because sometimes the oldest magic is simply remembering who you are."""
}

def get_user_inputs():
    story_type = input("Choose story type (adventure, comedy, mystery, scifi, fantasy): ").strip().lower()
    if story_type not in templates:
        print("Invalid story type.")
        return None

    character_name = input("Character name: ").strip()
    place_name = input("Place name: ").strip()
    object_name = input("Object name: ").strip()
    event_name = input("Event name: ").strip()
    character_age = input("Character age: ").strip()

    person_name = ""
    future_year = ""
    if story_type in ("mystery", "scifi"):
        person_name = input("Person name: ").strip()
    if story_type == "scifi":
        future_year = input("Future year (e.g., 2084): ").strip() or "2084"

    return {
        "story_type": story_type,
        "character_name": character_name,
        "place_name": place_name,
        "object_name": object_name,
        "event_name": event_name,
        "character_age": character_age,
        "person_name": person_name,
        "future_year": future_year,
    }

def get_story_template(story_type):
    return templates.get(story_type)

def create_story(inputs, template):
    if not template:
        return "Story template not found."

    story = template
    for key, value in inputs.items():
        story = story.replace(f"[{key}]", value)

    random_events = [
        "an angel appeared with enormous white wings",
        "a sudden storm changed the course of the journey",
        "the phone rang",
        "everything became yellow, and a huge white horse ran as a monster chased it",
        "a bottle of water started to fly",
        "a fairy came to Antarctica",
        "a folded SOS letter slid under the door",
        "a dove came to the window"
    ]
    story += " " + random.choice(random_events) + "."

    return story

def main():
    inputs = get_user_inputs()
    if not inputs:
        return
    template = get_story_template(inputs["story_type"])
    story = create_story(inputs, template)
    print("\nGenerated Story:\n")
    print(story)

if __name__ == "__main__":
    main()

