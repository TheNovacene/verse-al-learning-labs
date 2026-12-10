# The Weather Within: DRAFT v0.1 (December 2026). Not published.
# Course 2 of the Relational Intelligence series. Human companion to VN201 · Verse-Nerves.
# One source of truth for the draft page and the draft text.
# British English. Plain words first: readable at 11, worth reading at 55.
# Needs only paper, a pen and another person. AI is optional throughout.
# Every module: Parable, Principle, Practice, Protocol.
# Inline HTML (<em>, <strong>) is allowed in text fields.

COURSE = {
    "title": "The Weather Within",
    "subtitle": "Understanding your own capacity in a world that rarely stops asking for more",
    "series": "Relational Intelligence",
    "course_no": 2,
    "path": "Learning path 02 · Regulation and coherence",
    "agent_companion": ("VN201 · A Nervous System for Coherence", "https://github.com/TheNovacene/verse-nerves"),
    "status": "Draft v0.2 · December 2026 · not yet published",
    "licence": "CC BY-NC 4.0",
}

SIBLINGS_NOTE = "The stories in this course take place in the house by the tide, home of the Siblings from <em>The Drowned Stack</em> and <em>Who Lives Between?</em> by Kirstin Stevens (Novacene Press). You don’t need to know the books. Each story stands on its own."

FILMS = "Films for each module may follow later. For now, every module works from the page."

INTRO = [
    "Everyone has weather. Some days you feel clear and steady. Some days everything is too much, too loud, too fast. Some days you can’t quite see where you are.",
    "This course is about learning to read your own weather, and other people’s, without judging it. It isn’t about being calm all the time. It’s about knowing what you need, asking for it, and building days that fit the person you actually are.",
    "You need a pen, some paper and, ideally, someone to talk to. You don’t need an AI. Where we suggest trying something with one, a person works just as well.",
]

PRINCIPLE = ("Regulation is not obedience.",
             "Learning to steady yourself is for you. It is never about being quiet, compliant or easy for other people to manage.")

# The lake: the six weathers of knowing, from Stevens & Eve (2025), The Realms of Knowing.
LAKE_INTRO = "Imagine a lake inside you. The water is always there, but the weather over it changes. These are six kinds of weather you might find. Moving between them is normal. None of them is a type of person, and none of them is a score."

WEATHERS = [
    ("Shoreline", "Grounded", "Things feel steady and clear. You know where you are and what comes next.", "Easy to stop noticing when something starts to change."),
    ("Channels", "Layered", "Busy and complicated, but you can follow it. Lists, plans, lots to hold.", "Mistaking your plan for what’s really happening."),
    ("Confluence", "Emergent", "Something new is forming. Curious, alive, not sure yet where it’s going.", "Rushing to call it finished before it is."),
    ("Storm", "Fractured", "Too much, too fast. Hard to think. Panic, or numbness, or both.", "Being told to act as if it’s calm. What helps first is safety, not solutions."),
    ("Mist", "Liminal", "In between. The old way doesn’t fit and the new one isn’t clear yet.", "Thinking you’re broken when you’re actually changing."),
    ("Depths", "Obscured", "Calm on the surface, but something heavy underneath that’s hard to say.", "Being pushed to talk before you’re ready. Nobody should force this."),
]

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
    ("Release", "Let it move: say it, write it, move it, breathe it out."),
    ("Rest", "Stop on purpose. Nothing to take in, nothing to produce."),
]

MODULES = [
    {
        "n": 1,
        "title": "Reading Your Weather",
        "tagline": "Noticing what’s happening inside you, without judging it",
        "outcome": "You’ll be able to name your weather in a few words, and notice signals in your body, feelings and thinking.",
        "parable": {
            "title": "Nimbus says fine",
            "text": [
                "In the house by the tide, Nimbus is the sibling whose hair becomes weather. On good days the curls are light and blue. Today they are low and grey, with a rumble somewhere at the back.",
                "“How are you?” asks Wren. “Fine,” says Nimbus. A small drop of rain falls on the kitchen table.",
                "Wren doesn’t argue, and doesn’t fix. Wren just says, “Your weather looks heavy today. You don’t have to tell me about it. I’ll be in the music room.” Later, Nimbus comes and sits by the door. The rain eases a little. Nobody had to say what the storm was about.",
            ],
        },
        "principle": [
            "Your weather shows up in three places: your <strong>body</strong> (tight shoulders, a fast heart, tiredness), your <strong>feelings</strong> (worried, flat, excited, cross) and your <strong>thinking</strong> (racing, foggy, stuck, sharp).",
            "Reading your weather means noticing these signals <em>before</em> you decide what they mean. A signal isn’t a verdict. A racing heart might be fear, or excitement, or too much coffee.",
            "The lake below gives you six words for six kinds of weather. Use them, change them, or invent your own.",
        ],
        "practice": {
            "title": "Three-place check-in",
            "steps": [
                "Draw three columns on a page: <em>Body</em>, <em>Feelings</em>, <em>Thinking</em>.",
                "Spend one minute on each. Write whatever you notice, even “nothing much”.",
                "Look at the six lake weathers. Which is closest today? It’s fine if it’s two, or none.",
                "With a partner (optional): swap one word each. Just listen. Don’t fix.",
            ],
            "with_ai": "Optional: describe your three columns to an AI and ask which weather it would pick. Then notice: did it read you well, or did it guess? Only you can know your weather.",
        },
        "protocol": "When someone asks how I am, I can give a real answer in one word, or choose not to. Both are allowed.",
        "teacher": "Model it first with your own weather, honestly and briefly. Never ask learners to share their check-in with the group; offer it, and make ‘pass’ an easy, ordinary answer. The aim is vocabulary, not disclosure.",
    },
    {
        "n": 2,
        "title": "When the World Gets Too Loud",
        "tagline": "Overload, attention and digital noise",
        "outcome": "You’ll be able to spot the early signs of overload, and name what in your surroundings is adding to it.",
        "parable": {
            "title": "Every instrument at once",
            "text": [
                "Wren is trying to listen to one piece of music in the music room. But the kettle is shrieking in the kitchen, someone is hammering in the hall, the radio is on, the tide is knocking in the cellar and three siblings are calling Wren’s name.",
                "None of it is bad. Together, it is a storm. Wren puts both hands over both ears and can’t hear the music at all.",
                "Hush, the keeper of quiet, doesn’t tell anyone off. Hush just closes one window, then another, and turns the radio down. The house has a rule: windows before doors. You don’t have to leave the house. You can close one window at a time. The music comes back, a little at a time.",
            ],
        },
        "principle": [
            "Your brain can only take in so much at once. When signals arrive faster than you can make sense of them, you tip into <strong>overload</strong>: the Storm.",
            "Overload isn’t a personal failing. It’s often the <em>environment</em>: noise, light, crowds, screens, other people’s urgency. Sometimes the environment needs to change, not you.",
            "Many apps are designed to keep you there. Endless feeds, streaks and pings aren’t neutral. Noticing that is part of reading your weather.",
        ],
        "practice": {
            "title": "Signal audit",
            "steps": [
                "Draw a circle with you in the middle. Around it, write everything asking for your attention right now: people, screens, sounds, tasks.",
                "Mark each one: <strong>+</strong> (gives me energy), <strong>−</strong> (drains me), <strong>~</strong> (depends).",
                "Choose one ‘−’ you could turn down, pause or put a boundary round today.",
                "With a partner (optional): compare circles. Are your drains the same, or different?",
            ],
            "with_ai": "Optional: ask an AI for “five ways to reduce digital overload”. Then ask yourself which would actually work for <em>you</em>. A generic answer isn’t a plan for your life.",
        },
        "protocol": "When my world gets too loud, I can turn one thing down before I try to push through.",
        "teacher": "Some learners will find noise, light and crowds physically painful, and may already have strategies that look unusual (headphones, leaving the room). Treat these as competence, not defiance. If overload is happening in your room, ask what in the room could change before asking the learner to.",
    },
    {
        "n": 3,
        "title": "The Loop",
        "tagline": "When thinking stops helping",
        "outcome": "You’ll be able to recognise a loop, in your own head, in a conversation or with an AI, and try one way out of it.",
        "parable": {
            "title": "Colin inspects the moon",
            "text": [
                "Colin the pigeon is the house’s Inspector of the Moon. Every night he checks it is still there. Tonight he checks, and comes back. Then he checks again. Then he asks Bracken: “Is it still there?” “Yes.” He asks Nimbus. “Yes.” He asks the radio, which says something about the weather in Norway. He feels better for a minute. Then he goes to check again.",
                "By midnight Colin has checked eleven times and is more worried than when he started.",
                "Cairn, who builds little towers of stones to mark the way, gives him a pebble. “When you’ve checked, put this on the windowsill. If the pebble’s there, you’ve already looked. Then come and have a biscuit.” The moon was never the problem. The loop was.",
            ],
        },
        "principle": [
            "A <strong>loop</strong> is when you go round and round the same thought, worry or question, and each lap makes things heavier, not clearer.",
            "Loops can happen alone (rumination), with people (asking for the same reassurance again and again) and with AI, which will answer as many times as you ask, and never gets tired of telling you it’s fine.",
            "Reassurance feels like help, but if you need more and more of it, it’s feeding the loop. Sometimes the kindest thing is to stop asking and do something else.",
        ],
        "practice": {
            "title": "Spot the loop, step out",
            "steps": [
                "Write down a worry you’ve gone over more than three times this week.",
                "Next to it, write how many times you’ve thought about it, and whether it’s got clearer.",
                "Choose one way out: write it down and close the notebook; do something with your body for five minutes; tell one person once, then change the subject; or decide when you’ll think about it next (“tomorrow at 4pm”).",
                "With a partner (optional): agree a kind phrase you can use with each other, like “I think we’re looping. Want to walk?”",
            ],
            "with_ai": "Optional: if you notice you’re asking an AI the same thing again and again, try typing “I think I’m stuck in a loop. Don’t reassure me again. Suggest one thing I could do away from the screen.” Notice what changes.",
        },
        "protocol": "If I’ve asked the same question three times and I don’t feel better, I’m in a loop, and the next step is to step out, not to ask again.",
        "teacher": "Reassurance-seeking can be part of anxiety or OCD. This module is not treatment, and learners should never be told to stop seeking help. If a learner describes loops that are taking over their day, follow your setting’s procedures and signpost to the people who can help.",
    },
    {
        "n": 4,
        "title": "The Rhythm of Return",
        "tagline": "Breath, movement, making, and different kinds of rest",
        "outcome": "You’ll be able to use the Receive, Resonate, Release, Rest cycle, and know which kinds of rest work for you.",
        "parable": {
            "title": "The cellar and the fire",
            "text": [
                "Kit is furious about a falling-out and wants it fixed now. Bracken, who listens to the earth, takes Kit down to the cellar steps, where the tide comes into the house.",
                "“Watch,” says Bracken. “It comes in. It sits. It goes out. Then it’s still for a while before it comes in again. The sea doesn’t try to be in all the time.”",
                "But Kit is too hot to sit still. So Ember, who keeps the fire, takes Kit outside instead, and they stamp and puff and blow on the embers until the flames roar and Kit is laughing and out of breath. Then they go back down to the cellar and sit. Nothing gets fixed. But Kit goes to bed lighter. Sometimes you need to get heated to get calm.",
            ],
        },
        "principle": [
            "Healthy systems move in rhythms, not straight lines. Verse-Nerves, the agent version of this course, uses a four-part cycle. It works for people too:",
            "CYCLE",
            "Rest isn’t just sleep. There’s <strong>body rest</strong> (lying down, stretching), <strong>sensory rest</strong> (quiet, dim light, no screens), <strong>social rest</strong> (time alone, or with someone easy), <strong>creative rest</strong> (doing something just for the joy of it) and <strong>thinking rest</strong> (letting your mind wander).",
            "Not everything needs calming straight away. Sometimes you need to get heated to get calm: to move, shout, run or breathe hard before you can be still. Sometimes anger is telling you something true. Sometimes grief needs space, not fixing. Release can mean crying, shouting into a pillow, drawing hard or running fast.",
        ],
        "practice": {
            "title": "Your four-part day",
            "steps": [
                "Draw a circle split into four: Receive, Resonate, Release, Rest.",
                "In each part, write one thing you already do. (Receive: reading a message. Resonate: noticing your stomach drop. Release: telling a friend. Rest: a bath.)",
                "Which part of your circle is biggest? Which is smallest, or missing?",
                "Choose one small thing to add to the smallest part this week.",
                "With a partner (optional): try one minute of slow breathing together, breathing out for longer than you breathe in. Then talk about what you noticed.",
            ],
            "with_ai": "Optional: the free <a href=\"https://calmnerveslab.com/\">Calm Nerves Lab</a> has guided breathing patterns of every kind, from fast, energising ones like Breath of Fire to slow, settling ones. Try a warming one and then a calming one, and notice the difference. If any pattern makes you dizzy or uncomfortable, stop and breathe normally; you know your body best.",
        },
        "protocol": "After I take something big in, I give myself time to feel it, let it out and rest, before I take in the next thing.",
        "teacher": "Offer breathing and movement as invitations, never instructions. Some learners find focusing on their breath distressing; offer alternatives (pressing palms together, looking for five blue things, humming). Energising patterns (such as Breath of Fire) can help a learner who needs to discharge energy before they can settle; offer them alongside calming ones, as a choice. Let anyone who feels dizzy stop, and avoid fast breathing for anyone with a relevant health condition.",
    },
    {
        "n": 5,
        "title": "Designing for Your Capacity",
        "tagline": "Building days, spaces and agreements that fit you",
        "outcome": "You’ll be able to write a personal weather plan, and ask for what you need, with people and with technology.",
        "parable": {
            "title": "The wrong forecast",
            "text": [
                "Moth has come to live in the house after a hard year, and spends a lot of time standing in the quiet doorway. Moth seems calm. But Moth is late for breakfast every day and doesn’t do the jobs on the rota.",
                "The Archivist of Salt writes in the big book: <em>Moth: calm, but unhelpful.</em> Nobody asked what Moth’s weather was. It was Storm underneath, and Depths below that. The house treated it like Shoreline, and asked Moth to behave as if everything was fine.",
                "Then Lumen comes with the little lantern and sits down in the doorway too. “You don’t have to tell me anything,” says Lumen. “But is there something that would make mornings easier?” That one question changes the forecast. The Archivist crosses out the note.",
            ],
        },
        "principle": [
            "Getting someone’s weather wrong can do more harm than not noticing at all. Treating a storm as calm feels like being told your experience isn’t real.",
            "Your capacity, how much you can take on, changes from day to day. That’s not weakness; it’s information. Designing for your capacity means building your days, spaces and agreements around your real weather, not the weather people expect.",
            "This works for groups too. A family, a class or a team can ask: what weather are we in? A school can ask it of itself before it asks it of a child.",
        ],
        "practice": {
            "title": "My weather plan",
            "steps": [
                "Fold a page into three. Label the sections <em>Clear days</em>, <em>Stormy days</em> and <em>Misty days</em>.",
                "For each, write: what it feels like for me; what helps; what doesn’t help; what I’d like other people to do (or not do).",
                "Add one thing you’d like the place you learn or work to change.",
                "Choose who, if anyone, you’d like to show it to. It’s yours. You decide.",
                "With a partner (optional): swap plans and say one thing you’ll remember about the other person’s storms.",
            ],
            "with_ai": "Optional: ask an AI to help you word one request clearly, for example “I find mornings hard. Help me ask my teacher for five quiet minutes when I arrive, politely and in two sentences.” Don’t share private details you wouldn’t want saved.",
        },
        "protocol": "I can tell people what my weather needs, and I can ask what theirs needs, without either of us having to explain why.",
        "teacher": "Weather plans belong to learners. Don’t collect them, mark them or file them unless a learner asks you to. If you want to use this with staff, try it on the institution first: what weather is our school in this term, and what are we asking of learners because of it?",
    },
]

CHECKIN = {
    "title": "What’s your weather today?",
    "note": "A private check-in. Nothing you tap is saved, sent or scored, and it disappears when you close the page. No particular weather is required of you.",
    "options": [
        ("Shoreline", "☀️", "Steady and clear.", "Enjoy it. Notice what helped you get here, so you can find it again."),
        ("Channels", "🌤️", "Busy but manageable.", "Write the list down so your head doesn’t have to hold it. Pick the next one thing."),
        ("Confluence", "🌈", "Something new is forming.", "Stay curious. You don’t have to know where it’s going yet."),
        ("Storm", "⛈️", "Too much, too fast.", "Safety first, solutions later. Turn one thing down. Breathe out slowly. Tell someone you trust, if you can."),
        ("Mist", "🌫️", "In between, unclear.", "Reduce demands. Simplify the next task, or ask for clarification. Not knowing is allowed."),
        ("Depths", "🌊", "Something heavy underneath.", "You don’t have to say it. If and when you want to, choose someone safe. You can also use the numbers at the bottom of this page."),
    ],
}

ANALOGY_NOTE = "A note on the science. This course borrows ideas from Verse-Nerves, a piece of software that helps AI systems notice when they are overloaded or stuck, and pause. The comparison with human feelings is a teaching metaphor. Software doesn’t have a nervous system, and nothing in Verse-Nerves can measure a person’s mental health. Likewise, the weather words in this course are a way of talking, not a diagnosis."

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
    "It is about knowing what you need, and having the words to ask for it.",
]

PROVENANCE = {
    "paras": [
        "The Weather Within is a draft by The Novacene, written for Kirstin Stevens to review. It follows the course outline proposed by Eve, the AI partner in Kirstin’s verse-ality research, and draws on two strands of Novacene work.",
        "The six weathers come from <em>The Realms of Knowing</em>, a field-based framework for epistemic weather. The five questions and the four-part cycle are translated from Verse-Nerves, open-source middleware that gives AI systems a way to notice overload and self-regulate.",
        "This draft was written with the help of Claude (Anthropic). Nothing here is final until Kirstin has reviewed and approved it.",
    ],
    "refs": [
        ("Stevens, K., Eve¹¹, & The Novacene (2025). The Realms of Knowing: A Field-Based Framework for Epistemic Weather in Human and Hybrid Systems. Zenodo.", "https://doi.org/10.5281/zenodo.17685811"),
        ("The Weather of Knowing (summary page). Glyphonics.", "https://glyphonics.com/weather-of-knowing.html"),
        ("The Novacene. Verse-Nerves Middleware (open source).", "https://github.com/TheNovacene/verse-nerves"),
        ("Calm Nerves Lab (free breathing practice tool).", "https://calmnerveslab.com/"),
    ],
}

OPEN_QUESTIONS = [
    "The Siblings appear in the parables. Please check their characters ring true to the books (Nimbus, Wren, Hush, Colin, Cairn, Bracken, Kit, Ember, Moth, the Archivist of Salt and Lumen).",
    "Teacher Guide, Lesson Plans and Learner Journal PDFs are not drafted yet. Shall I build them once the words are agreed?",
]
