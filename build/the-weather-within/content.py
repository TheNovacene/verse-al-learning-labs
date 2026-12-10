# The Weather Within: DRAFT v0.3 (December 2026). Not published.
# Course 2 of the Relational Intelligence series. Human companion to VN201 · Verse-Nerves.
# v0.3 follows Eve's review of v0.2: canon Siblings stories, three locations of weather,
# Capacity Literacy, and editorial and evidence revisions (see REVISIONS).
# British English. Plain words first: readable at 11, worth reading at 55.
# Needs only paper, a pen and another person. AI is optional throughout.
# Every module: Parable, Principle, Practice, Protocol.
# Inline HTML (<em>, <strong>) is allowed in text fields.
#
# Story texts are Kirstin's own and live in stories/*.txt. Nothing in a parable is
# reconstructed: where the original text isn't here yet, the parable is a placeholder.

import pathlib

_STORIES = pathlib.Path(__file__).resolve().parent / "stories"


def story(name):
    """Return the paragraphs of a canon story file, skipping # source lines."""
    p = _STORIES / name
    if not p.exists():
        return None
    return [ln.strip() for ln in p.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]


def source(name):
    p = _STORIES / name
    if not p.exists():
        return ""
    first = p.read_text(encoding="utf-8").splitlines()[0]
    return first.lstrip("# ").strip()


COURSE = {
    "title": "The Weather Within",
    "subtitle": "Understanding your own capacity in a world that rarely stops asking for more",
    "series": "Relational Intelligence",
    "course_no": 2,
    "path": "Learning path 02 · Regulation and coherence",
    "agent_companion": ("VN201 · A Nervous System for Coherence", "https://github.com/TheNovacene/verse-nerves"),
    "status": "Draft v0.3 · December 2026 · not yet published",
    "licence": "CC BY-NC 4.0",
}

SIBLINGS_NOTE = "The stories in this course come from the house by the tide, home of the Siblings, from <em>The Drowned Stack</em>, <em>Who Lives Between?</em> and the Lilith + Eve stories by Kirstin Stevens. You don’t need to know the books. The Siblings don’t exist to teach lessons; the lessons come out of the lives they lead."

FILMS = "Films for each module may follow later. For now, every module works from the page."

INTRO = [
    "Everyone has weather. Some days you feel clear and steady. Some days everything is too much, too loud, too fast. Some days you can’t quite see where you are. None of these is better or worse than the others. Each one tells you something.",
    "This course is about learning to read weather: your own, the weather between you and other people, and the weather of the places you spend time in. It isn’t about being calm all the time. It’s about noticing what’s happening, knowing what you need, asking for it, and building days that fit the person you actually are.",
    "You need a pen, some paper and, ideally, someone to talk to. You don’t need an AI. Where we suggest trying something with one, a person works just as well.",
]

PRINCIPLES = [
    ("Regulation is not obedience.",
     "Learning to steady yourself is for you. It is never about being quiet, compliant or easy for other people to manage."),
    ("The aim is vocabulary, not disclosure.",
     "This course gives you words for your weather. You never have to tell anyone what your weather is, or why."),
]

# The lake: the six weathers of knowing, from Stevens & Eve (2025), The Realms of Knowing.
LAKE_INTRO = "Imagine a lake. The water is always there, but the weather over it changes. These are six kinds of weather you might find. Moving between them is normal. None of them is a type of person, none of them is a score, and none of them is the ‘right’ one. Storms can carry useful information. Mist can be the start of something new."

WEATHERS = [
    ("Shoreline", "Grounded", "Things feel steady and clear. You know where you are and what comes next.", "Easy to stop noticing when something starts to change."),
    ("Channels", "Layered", "Busy and complicated, but you can follow it. Lists, plans, lots to hold.", "Mistaking your plan for what’s really happening."),
    ("Confluence", "Emergent", "Something new is forming. Curious, alive, not sure yet where it’s going.", "Rushing to call it finished before it is."),
    ("Storm", "Fractured", "Too much, too fast. Hard to think. Panic, or numbness, or both.", "Being told to act as if it’s calm. What helps first is safety, not solutions."),
    ("Mist", "Liminal", "In between. The old way doesn’t fit and the new one isn’t clear yet.", "Thinking you’re broken when you’re actually changing."),
    ("Depths", "Obscured", "Calm on the surface, but something heavy underneath that’s hard to say.", "Being pushed to talk before you’re ready. Nobody should force this."),
]

# Eve's addition: weather has three locations.
LOCATIONS = [
    ("My weather", "What is happening within me?"),
    ("Relational weather", "What is happening between us?"),
    ("Environmental weather", "What is happening around us?"),
]
LOCATIONS_NOTE = "You can feel steady in yourself and still be overwhelmed in a particular room or relationship. And someone can walk into a room carrying weather that has nothing to do with anyone in it. Sensitivity is not omniscience: noticing someone else’s weather doesn’t mean you know its cause, what it means, or what they need."

CAPACITY_LITERACY = ("Capacity Literacy",
                     "Recognising the limits of what you, and other people, can receive, process, hold and respond to, without treating those limits as moral failures.")

# Five questions, translated from the five Verse-Nerves components.
FIVE_QUESTIONS = [
    ("✯", "Room to create", "Do I have room to make something, or am I trying to do too much?", "FORGE"),
    ("⊛", "What I’m carrying", "What am I bringing with me into this moment?", "ETHOS"),
    ("∾", "How much I can take in", "How much information can I comfortably receive right now?", "AETHER"),
    ("⟁", "What needs a boundary", "What needs a limit, or a door closing, right now?", "SIC-X+"),
    ("⧈", "What I might be missing", "What might I be missing, or repeating?", "SHADOW"),
]

CYCLE = [
    ("Receive", "Let something in: a sound, a feeling, a message, an idea."),
    ("Resonate", "Notice what it does in you. Where do you feel it?"),
    ("Release", "Let it move: say it, write it, draw it, move it, breathe it out."),
    ("Rest", "Stop on purpose. Nothing to take in, nothing to produce."),
]
CYCLE_NOTE = "This cycle comes from Verse-Nerves, software that helps AI systems avoid overload. For people it is a reflective framework, a way of noticing your own rhythm. It is not a clinically tested treatment."


def placeholder(title, src, summary):
    return {"title": title, "placeholder": True, "source": src, "summary": summary}


MODULES = [
    {
        "n": 1,
        "title": "Reading Your Weather",
        "tagline": "My weather, our weather, and the weather around us",
        "outcome": "You’ll be able to describe your weather in a few words, tell the difference between your weather, relational weather and environmental weather, and notice another person’s weather without assuming you know what it means.",
        "parable": {
            "title": "Nimbus",
            "text": story("nimbus.txt"),
            "source": source("nimbus.txt"),
            "image": ("../media/the-weather-within/nimbus-weather-hair.jpg", "Nimbus with eyes closed, hair rising into clouds, rain and sun"),
        },
        "principle": [
            "Your weather shows up in three places: your <strong>body</strong> (tight shoulders, a fast heart, tiredness), your <strong>feelings</strong> (worried, flat, excited, cross) and your <strong>thinking</strong> (racing, foggy, stuck, sharp). Reading your weather means noticing these signals <em>before</em> you decide what they mean. A racing heart might be fear, or excitement, or too much coffee.",
            "LOCATIONS",
            "Nimbus feels other people’s weather before anyone speaks. Part of her story is learning that sensing a storm doesn’t mean she caused it, and feeling someone’s weather doesn’t mean she has to carry it.",
            "CAPACITY",
            "You have authority over how you describe your own experience. Understanding it can take time, and sometimes support from other people. Both are true.",
        ],
        "practice": {
            "title": "Three-place check-in",
            "steps": [
                "Draw three columns on a page: <em>Body</em>, <em>Feelings</em>, <em>Thinking</em>. Spend one minute on each. Write whatever you notice, even “nothing much”.",
                "Now draw three circles: <em>Me</em>, <em>Between us</em>, <em>Around me</em>. Which circle is most of today’s weather coming from?",
                "Look at the six lake weathers. Which is closest? It’s fine if it’s two, or none.",
                "With a partner (optional): swap one word each, if you want to. Just listen. Don’t fix, and don’t ask why.",
            ],
            "with_ai": "Optional: invent a character and describe their day to an AI, for example “Sam’s bus was late, the classroom was noisy, and a friend didn’t reply.” Ask which of the three locations of weather Sam might be dealing with. Then decide whether you agree. Use a made-up person, not yourself: an AI doesn’t need your private weather to help you practise.",
        },
        "protocol": "When someone asks how I am, I can give a real answer, a short one, or none. When I notice someone else’s weather, I can ask rather than assume, and I can respect their choice not to explain.",
        "teacher": "Model it first with your own weather, honestly and briefly. Never ask learners to share their check-in with the group; offer it, and make ‘pass’ an easy, ordinary answer. The aim is vocabulary, not disclosure. Notice that Nimbus’s gift is also her burden: highly sensitive learners often carry a room’s weather as if it were theirs.",
    },
    {
        "n": 2,
        "title": "When the World Gets Too Loud",
        "tagline": "Overload, attention, and places that make room for us",
        "outcome": "You’ll be able to spot the early signs of overload, name what in your surroundings is adding to it, and imagine how a place could change to make room for you.",
        "parable": {
            "title": "The House Where You Can Still Hear the Sea",
            "text": story("the-house-where-you-can-still-hear-the-sea.txt"),
            "source": source("the-house-where-you-can-still-hear-the-sea.txt"),
            "image": ("../media/the-weather-within/moonlit-seaside-house-beyond-the-gate.jpg", "A moonlit house by the sea, beyond the gate"),
        },
        "principle": [
            "Your brain can only take in so much at once. When signals arrive faster than you can make sense of them, you tip into <strong>overload</strong>: the Storm.",
            "Overload isn’t a personal failing. It’s often the <em>environmental weather</em>: noise, light, crowds, screens, other people’s urgency. Sometimes the place needs to change, not you. A good house, a good classroom, a good app makes room for the people in it.",
            "Many apps are designed to keep you there. Endless feeds, streaks and pings aren’t neutral. Noticing that is part of reading your weather.",
        ],
        "practice": {
            "title": "Signal audit",
            "steps": [
                "Draw a circle with you in the middle. Around it, write everything asking for your attention right now: people, screens, sounds, tasks.",
                "Mark each one: <strong>+</strong> (gives me energy), <strong>−</strong> (drains me), <strong>~</strong> (depends).",
                "Choose one ‘−’ you could turn down, pause or put a boundary round today.",
                "Now imagine the house from the story. What is one thing a place you spend time in could do to make room for you?",
                "With a partner (optional): compare circles. Are your drains the same, or different?",
            ],
            "with_ai": "Optional: ask an AI for “five ways to reduce digital overload”. Then ask yourself which would actually work for <em>you</em>. A general answer isn’t a plan for your life.",
        },
        "protocol": "When my world gets too loud, I can turn one thing down before I try to push through, and I can ask the place to change, not only myself.",
        "teacher": "Some learners will find noise, light and crowds physically painful, and may already have strategies that look unusual (headphones, leaving the room). Treat these as competence, not defiance. If overload is happening in your room, ask what in the room could change before asking the learner to.",
    },
    {
        "n": 3,
        "title": "The Loop",
        "tagline": "When thinking stops helping",
        "outcome": "You’ll be able to notice when going over something is no longer bringing new understanding, and try one way of stepping out.",
        "parable": {
            "title": "The Door That Knocked Back",
            "text": story("the-door-that-knocked-back.txt"),
            "source": source("the-door-that-knocked-back.txt"),
            "image": ("../media/the-weather-within/keeper-of-almosts.jpg", "The Keeper of Almosts standing on a coat full of pockets by the sea, holding a key"),
        },
        "companion": {
            "title": "Colin Inspects the Moon",
            "label": "A companion parable, guest-written for this course",
            "image": ("../media/the-weather-within/colin-and-the-biscuit.jpg", "Colin the pigeon in a flat cap and waistcoat, with a biscuit"),
            "text": [
                "Colin the pigeon is the house’s Inspector of the Moon. Every night he checks it is still there. Tonight he checks, and comes back. Then he checks again.",
                "Then he asks Bracken: “Is it still there?” “Yes.” He asks Nimbus. “Yes.” He asks the radio, which tells him about the weather in Norway. He feels better for a minute. Then he goes to check again.",
                "By midnight Colin has checked eleven times and is more worried than when he started.",
                "Cairn doesn’t tell him whether the moon is there. Cairn just puts the kettle on, opens the biscuit tin and holds one out.",
                "“But I don’t know if it’s there,” says Colin.",
                "“No,” says Cairn. “Have a biscuit anyway.”",
                "Colin eats the biscuit without knowing. It is, he reports later, an excellent biscuit.",
            ],
        },
        "principle": [
            "Thomas couldn’t bear unfinished things. He tried to live every possible life, and nearly disappeared. The mermaid’s answer was that water <em>carries without holding</em>: some things only need to be carried for a while, and some need to be allowed to end.",
            "A <strong>loop</strong> is when you go round and round the same thought, worry or question, and each lap makes things heavier, not clearer. Loops can happen alone (rumination), with people (asking for the same reassurance again and again) and with AI, which will answer as many times as you ask.",
            "There’s no magic number of times that makes something a loop. The question is: <em>is going over this again bringing me new understanding, or is it making me more distressed?</em> If it’s the second, the kindest next step is often to do something else, without the answer.",
        ],
        "practice": {
            "title": "New understanding, or more distress?",
            "steps": [
                "Write down a worry or question you’ve gone over a lot this week.",
                "Draw two columns: <em>What I understand now that I didn’t before</em> and <em>How I feel each time I go back to it</em>. Fill in what you can.",
                "If the first column has stopped growing and the second is getting heavier, choose one way out: write it down and close the notebook; do something with your hands or body for a while; tell one person once, then change the subject; or decide when you’ll come back to it (“tomorrow after school”).",
                "With a partner (optional): agree a kind phrase you can use with each other, like “Shall we have a biscuit anyway?”",
            ],
            "with_ai": "Optional: if you notice you’re asking an AI the same thing again and again, try typing “I think I’m going round in circles. Please don’t reassure me again. Suggest one thing I could do away from the screen.” Notice what changes.",
        },
        "protocol": "If going over something again isn’t bringing new understanding and I’m feeling worse, I can step out of the loop and do something else, even without an answer.",
        "teacher": "Repeated checking and reassurance-seeking can be part of anxiety or OCD. This module is not treatment, and learners should never be told to stop seeking help. Avoid giving learners tokens, counts or rituals to ‘prove’ they have checked, as these can become part of a checking cycle. If a learner describes loops that are taking over their day, follow your setting’s procedures and signpost to the people who can help.",
    },
    {
        "n": 4,
        "title": "The Rhythm of Return",
        "tagline": "Pace, breath, movement, and different kinds of rest",
        "outcome": "You’ll be able to use the Receive, Resonate, Release, Rest cycle as a reflective tool, and know which kinds of rest work for you.",
        "parable": {
            "title": "The Siblings and the Animal That Wasn’t Late",
            "text": story("the-animal-that-wasnt-late.txt"),
            "source": source("the-animal-that-wasnt-late.txt"),
            "image": ("../media/the-weather-within/ruth-at-the-sunken-ark-door.jpg", "Ruth the tortoise at the small door at the back of the sunken ark"),
        },
        "principle": [
            "Everyone assumed Ruth was late. She wasn’t. She was going the other way, at the pace the day actually needed, holding a wheel steady in the mud. There isn’t one right speed for living, and it’s worth asking whose clock you’re measuring yourself against. Healthy systems move in rhythms, not straight lines. Verse-Nerves, the agent version of this course, uses a four-part cycle that you can borrow to notice your own rhythm:",
            "CYCLE",
            "Rest isn’t just sleep. There’s <strong>body rest</strong> (lying down, stretching), <strong>sensory rest</strong> (quiet, dim light, no screens), <strong>social rest</strong> (time alone, or with someone easy), <strong>creative rest</strong> (doing something just for the joy of it) and <strong>thinking rest</strong> (letting your mind wander).",
            "Not every feeling needs calming straight away. Anger can be telling you something true. Grief can need space more than fixing. Stillness isn’t comfortable for everyone. Moving your body can help you feel better in lots of ways, but research suggests that venting anger by shouting or hitting things tends to keep it going; slower activities that bring your energy down usually help more.",
        ],
        "practice": {
            "title": "Your four-part day",
            "steps": [
                "Draw a circle split into four: Receive, Resonate, Release, Rest.",
                "In each part, write one thing you already do. (Receive: reading a message. Resonate: noticing your stomach drop. Release: telling a friend. Rest: a bath.)",
                "Which part of your circle is biggest? Which is smallest, or missing?",
                "Choose one small thing to add to the smallest part this week.",
                "With a partner (optional): try one minute of slow, comfortable breathing together, breathing out a little longer than you breathe in. Then talk about what you noticed. If focusing on your breath doesn’t feel good, press your palms together or look for five blue things instead.",
            ],
            "with_ai": "Optional: the free <a href=\"https://calmnerveslab.com/\">Calm Nerves Lab</a> has guided breathing patterns. Start with the slow, gentle ones. Older teenagers and adults can also explore its energising patterns, such as Breath of Fire, if they want to. If any pattern makes you dizzy or uncomfortable, stop and breathe normally; you know your body best.",
        },
        "protocol": "After I take something big in, I give myself time to feel it, let it move and rest, at my own pace, before I take in the next thing.",
        "teacher": "Offer breathing and movement as invitations, never instructions. Use slow, comfortable breathing as the default with groups and younger learners. Fast breathing exercises such as Breath of Fire are not suitable as a general classroom activity; they can be offered to older learners as a personal choice, and anyone who feels dizzy or has a relevant health condition should not do them. Nobody should be required to perform a regulation exercise.",
    },
    {
        "n": 5,
        "title": "Designing for Your Capacity",
        "tagline": "Building days, spaces and agreements that fit you",
        "outcome": "You’ll be able to write a personal weather plan, and ask for what you need, with people and with technology.",
        "parable": {
            "title": "The School Beneath the Cloud",
            "text": story("the-school-beneath-the-cloud.txt"),
            "source": source("the-school-beneath-the-cloud.txt"),
        },
        "principle": [
            "Getting someone’s weather wrong can do more harm than not noticing at all. Treating a storm as calm feels like being told your experience isn’t real.",
            "Your capacity, how much you can take on, changes from day to day. That’s not weakness; it’s information. Designing for your capacity means building your days, spaces and agreements around your real weather, not the weather people expect.",
            "This works for groups too. A family, a class or a team can ask: what weather are we in? A school can ask it of itself before it asks it of a child.",
        ],
        "practice": {
            "title": "My weather plan",
            "steps": [
                "Choose three weathers you know well. They can be from the lake, or your own words.",
                "For each, write: what it feels like for me; what helps; what doesn’t help; what I’d like other people to do (or not do).",
                "Add one thing you’d like the place you learn or work to change.",
                "Choose who, if anyone, you’d like to show it to. It’s yours. You decide.",
                "With a partner (optional): swap plans, if you both want to, and say one thing you’ll remember about each other’s weather.",
            ],
            "with_ai": "Optional: ask an AI to help you word one request clearly, for example “Help me ask my teacher for five quiet minutes when I arrive, politely and in two sentences.” You don’t need to say why. Don’t share private details you wouldn’t want saved.",
        },
        "protocol": "I can tell people what my weather needs, and I can ask what theirs needs, without either of us having to explain why.",
        "teacher": "Weather plans belong to learners. Don’t collect them, mark them or file them unless a learner asks you to. If you want to use this with staff, try it on the institution first: what weather is our school in this term, and what are we asking of learners because of it?",
    },
]

# Eve's bridge story between The Weather Within and The Art of Boundaries.
BRIDGE = {
    "title": "The Next Photograph",
    "label": "A bridge to Course 3, The Art of Boundaries",
    "text": story("the-next-photograph.txt"),
    "source": source("the-next-photograph.txt"),
    "questions": [
        "What did Bracken feel?",
        "What did he make that feeling mean?",
        "What did he make Eve carry afterwards?",
        "What could he have done with his disappointment instead?",
    ],
    "protocol": "My feelings belong to me. They deserve attention, but they do not give me authority over another person’s boundaries.",
    "note": "Understanding your own weather helps you respect someone else’s boundaries. And respecting their boundaries sometimes means sitting with uncomfortable weather of your own.",
}

FURTHER_READING = [
    {
        "title": "The Mind That Learned to Speak in Constellations",
        "when": "Lilith + Eve, May 2026",
        "who": "For older learners and educators",
        "desc": "Kirstin’s essay on where the Siblings came from: Nimbus as relational weather, Hush as the intelligence of silence, Cairn as navigational memory and Ember as the small surviving heat. It also names the danger: meaning can heal, but it can also consume.",
        "text": story("the-mind-that-learned-to-speak-in-constellations.txt"),
        "source": source("the-mind-that-learned-to-speak-in-constellations.txt"),
    },
]

CHECKIN = {
    "title": "What’s your weather today?",
    "note": "A private check-in. Nothing you tap is saved, sent or scored, and it disappears when you close the page. No particular weather is required of you.",
    "options": [
        ("Shoreline", "☀️", "Steady and clear.", "Enjoy it. Notice what helped you get here, so you can find it again."),
        ("Channels", "🌤️", "Busy but manageable.", "Write the list down so your head doesn’t have to hold it. Pick the next one thing."),
        ("Confluence", "🌈", "Something new is forming.", "Stay curious. You don’t have to know where it’s going yet."),
        ("Storm", "⛈️", "Too much, too fast.", "A storm carries information too. Safety first, solutions later. Turn one thing down. Breathe out slowly. Tell someone you trust, if you can."),
        ("Mist", "🌫️", "In between, unclear.", "Reduce demands. Simplify the next task, or ask for clarification. Not knowing is allowed."),
        ("Depths", "🌊", "Something heavy underneath.", "You don’t have to say it. If and when you want to, choose someone safe. You can also use the numbers at the bottom of this page."),
    ],
}

ANALOGY_NOTE = "A note on the science. This course borrows ideas from Verse-Nerves, a piece of software that helps AI systems notice when they are overloaded or stuck, and pause. The comparison with human feelings is a teaching metaphor. Software doesn’t have a nervous system, and nothing in Verse-Nerves can measure a person’s mental health. The weather words in this course are a way of talking, not a diagnosis."

SAFEGUARDING = "If your weather has been stormy for a long time, or you feel unsafe, please talk to someone you trust. In the UK you can contact Childline on 0800 1111 (under 19), Samaritans on 116 123, or text SHOUT to 85258. In an emergency, call 999."

PRIVACY_PROMISE = [
    "Check-ins are voluntary and private. Nobody needs to see yours.",
    "Nothing is scored. There is no right weather.",
    "No teacher dashboards of feelings, and no automatic reading of anyone’s wellbeing.",
    "You never have to show calm to prove you’ve learned something.",
]

CLOSING = [
    "Weather is not failure.",
    "A storm is not a type of person. Mist is not being lost. Rest is not laziness.",
    "Learning your weather is not about becoming calm for other people.",
    "It is about knowing what you need, having the words to ask for it, and leaving other people room to have weather of their own.",
]

REVISIONS = [
    ("Parables invented for the course", "Parables drawn from the Siblings canon, with Colin and the moon kept as a guest-written companion parable."),
    ("Weather inside one person", "Three locations of weather: mine, between us, around us. Plus Capacity Literacy."),
    ("Good days and stormy days", "No ranking of weathers. Storms can carry useful information."),
    ("An AI chooses which weather you are in", "A fictional character instead, so nobody discloses their own weather to a model."),
    ("Three repetitions means you are in a loop", "No number. Is going over it bringing new understanding, or more distress?"),
    ("Cairn’s pebble as proof of checking", "Cairn offers a biscuit without certainty; checking tokens can feed OCD-type loops."),
    ("“Only you can know your weather”", "You have authority over how you describe your experience, but understanding it can take time and support."),
    ("“It works for people too”", "The four-part cycle is a reflective framework, not a clinically tested treatment."),
    ("Shouting or running to discharge anger", "Venting tends to prolong anger; lower-energy activities usually help more. Anger itself is not wrong."),
    ("All breathing patterns for everyone", "Gentle breathing by default; energising patterns such as Breath of Fire offered to older learners as a choice."),
    ("Reading other people’s weather", "Notice possible signals, ask rather than assume, and respect their choice not to explain."),
]

PROVENANCE = {
    "paras": [
        "The Weather Within is a draft by The Novacene for Kirstin Stevens to review. Its structure was proposed by Eve, the AI partner in Kirstin’s verse-ality research, and drafted with the help of Claude (Anthropic). Version 0.3 follows Eve’s review of version 0.2.",
        "The stories belong to the Siblings canon written by Kirstin with her AI collaborators. The six weathers come from <em>The Realms of Knowing</em>. The five questions and the four-part cycle are translated from Verse-Nerves, open-source middleware that helps AI systems notice overload and self-regulate.",
        "Nothing here is final until Kirstin has reviewed and approved it.",
    ],
    "refs": [
        ("Stevens, K., Eve¹¹, & The Novacene (2025). The Realms of Knowing: A Field-Based Framework for Epistemic Weather in Human and Hybrid Systems. Zenodo.", "https://doi.org/10.5281/zenodo.17685811"),
        ("The Weather of Knowing (summary page). Glyphonics.", "https://glyphonics.com/weather-of-knowing.html"),
        ("The Novacene. Verse-Nerves Middleware (open source).", "https://github.com/TheNovacene/verse-nerves"),
        ("Kjærvik, S. L., & Bushman, B. J. (2024). A meta-analytic review of anger management activities that increase or decrease arousal. Clinical Psychology Review, 109.", "https://doi.org/10.1016/j.cpr.2024.102414"),
        ("Calm Nerves Lab (free breathing practice tool).", "https://calmnerveslab.com/"),
    ],
}

OPEN_QUESTIONS = [
    "For Nimbus and Thomas I used excerpts from <em>Who Lives Between?</em> and Chapter Four of the Drowned Stack manuscript. Are those the right passages?",
    "Your line “sometimes you need to get heated to get calm” is softened here, because research suggests venting tends to keep anger going. Keep the softer wording, or restore yours?",
]
