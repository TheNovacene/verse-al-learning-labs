"""Educator Guide, Lesson Plan and Learner Journal content for The Weather Within.

The course text (stories, principles, practices, protocols) lives in content.py
and was agreed by Kirstin in December 2026. This file adds only the classroom
scaffolding around it: timings, spoken introductions, discussion questions,
extension tasks and journal prompts.
"""

GUIDE_INTRO = [
    "The Weather Within is a five-module course about capacity: how much you, and the people around you, can receive, process, hold and respond to on a given day. It uses the language of weather because weather changes, belongs to nobody, and is never a moral failing.",
    "Each module follows the same four steps. A <strong>Parable</strong> from the Siblings stories by Kirstin Stevens. A <strong>Principle</strong> in plain language. A <strong>Practice</strong> that needs only paper, a pen and, if learners want, another person. And a <strong>Protocol</strong>: one sentence learners can carry out of the room.",
    "It is the human companion to VN201 Verse-Nerves, a course for AI agents on learning5d.ai. The comparison between software and people is a teaching metaphor, and the guide says so to learners.",
]

WHO_FOR = [
    "Learners aged 11 to adult, including mixed-age groups and families",
    "PSHE, RSHE, wellbeing and tutor time",
    "Youth programmes, alternative provision and online classrooms",
    "Staff CPD on capacity, regulation and inclusive environments",
]

WHAT_YOU_NEED = [
    "Paper and pens, or the free Learner Journal",
    "A copy of the parable for each module (read aloud, or printed)",
    "No AI accounts. Every AI activity is optional and uses made-up characters",
    "Optional: a quiet corner and a way to dim the lights",
]

SAFE_SPACE = [
    ("Pass is an ordinary answer", "Every check-in, share and exercise can be declined without explanation. Say this at the start of every lesson, and model passing yourself."),
    ("Vocabulary, not disclosure", "The aim is words for weather, not stories about it. Learners can describe a character, a place or a hypothetical instead of themselves."),
    ("Nothing is collected or scored", "Don’t gather journals, weather plans or check-ins. Don’t build a display, chart or dashboard of anyone’s feelings."),
    ("No weather is required", "Learners never have to look calm to show they’ve learned something. A stormy learner who can name the storm has done the work."),
    ("Regulation is not obedience", "Breathing and movement are invitations. Nobody is told to calm down using this course’s language."),
    ("Ask the place before the person", "When overload happens in your room, look first at what the room could change: noise, light, pace, demands."),
]

SAFEGUARDING_STAFF = "Some learners will recognise themselves in Storm or Depths more than you expect. If a learner discloses harm, or describes distress that is taking over their days, follow your setting’s safeguarding procedures. This course is educational. It is not therapy, screening or treatment, and it must never be used to assess or label a learner."

AGE_NOTES = [
    ("11 to 13", "Read the parables aloud and pause often. Keep practices short and concrete. Use the AI activities as teacher-led demonstrations, if at all, and check each tool’s age requirements."),
    ("14 to 18", "Learners can read the parables in pairs. The ideas of relational and environmental weather land well here, especially around group chats, school spaces and apps designed to hold attention."),
    ("Adults and staff", "Run each practice on the organisation as well as the individual: what weather is our team in, and what are we asking of people because of it?"),
]

# Per-module classroom scaffolding. Keys match module numbers in content.py.
LESSONS = {
    1: {
        "time": "45–60 minutes",
        "script": "Today we’re going to learn a way of talking about how we are that doesn’t need anyone to explain themselves. We’ll use weather words. Weather isn’t good or bad, it just changes, and it isn’t your fault. We’ll start with a story about Nimbus, who can feel the weather in a room before anybody speaks.",
        "steps": [
            ("Arrive", "5 min", ["Say that pass is an ordinary answer today and every day. Introduce the six lake weathers briefly, without asking anyone to choose one yet."]),
            ("The Parable: Nimbus", "10 min", ["Read the story aloud. Ask: what does Nimbus notice that other people don’t? What does it cost her?"]),
            ("The Principle", "10 min", ["Introduce the three places weather shows up (body, feelings, thinking) and the three locations (my weather, between us, around us). Read the note that sensitivity is not omniscience."]),
            ("The Practice: Three-place check-in", "15–20 min", ["Learners work privately on paper. Partner sharing is optional and should be one word each, listened to without questions."]),
            ("The Protocol", "5 min", ["Read the protocol together. Learners can copy it into their journal, or not."]),
        ],
        "discuss": [
            "Can you feel a room’s weather without knowing why it’s there?",
            "What’s the difference between noticing someone’s weather and deciding what it means?",
            "Is it possible to be steady in yourself and still overwhelmed in a particular place?",
        ],
        "extension": "Notice one moment this week when the weather around you changed your weather. Write three words about it. You don’t have to show anyone.",
    },
    2: {
        "time": "45–60 minutes",
        "script": "Some days the world is simply too loud. Today isn’t about learning to cope with more. It’s about noticing what’s adding to the noise, and imagining places that make room for us. Our story is very short. It’s about a house where you can shut the door and still hear the sea.",
        "steps": [
            ("Arrive", "5 min", ["If you can, lower the lights or the noise in the room for the first few minutes, without comment. Later you can ask whether anyone noticed."]),
            ("The Parable: The House Where You Can Still Hear the Sea", "10 min", ["Read it slowly. Ask: what makes this house feel safe? Which detail would you keep for a place of your own?"]),
            ("The Principle", "10 min", ["Overload as environmental weather. Discuss apps designed to keep us there: streaks, pings, endless feeds."]),
            ("The Practice: Signal audit", "15–20 min", ["Individual circles first. Comparing circles with a partner is optional."]),
            ("The Protocol", "5 min", ["Read it together. Ask for one idea the class could try to make the room quieter."]),
        ],
        "discuss": [
            "Lilith leaves the lamp above the stove on for whoever turns up at three in the morning. What would that look like in a school?",
            "Hush lets a silence go all the way to its end. Why is that hard to do?",
            "Which of your drains are designed to drain you?",
        ],
        "extension": "Choose one place you spend time in. Draw or describe one change that would make room for you there.",
    },
    3: {
        "time": "45–60 minutes",
        "script": "Thinking is usually how we solve things. But sometimes thinking turns into going round in circles, and each lap makes things heavier. Today we’ll meet the Keeper of Almosts, who couldn’t bear unfinished things, and Colin the pigeon, who checks the moon rather too often.",
        "steps": [
            ("Arrive", "5 min", ["Remind learners that pass is ordinary. Note that today’s topic can feel close to home for some people."]),
            ("The Parable: The Door That Knocked Back", "10 min", ["Read the excerpt. Ask: what does “carries without holding” mean?"]),
            ("The companion: Colin Inspects the Moon", "5 min", ["Read it for lightness. Ask why Cairn offers a biscuit instead of an answer."]),
            ("The Principle", "10 min", ["Loops alone, with people and with AI. The key question: new understanding, or more distress?"]),
            ("The Practice: New understanding, or more distress?", "15 min", ["Learners may choose a made-up worry rather than a real one."]),
            ("The Protocol", "5 min", ["Agree the class’s own kind phrase for stepping out of a loop, if learners want one."]),
        ],
        "discuss": [
            "Why might the radio’s weather in Norway help Colin for only a minute?",
            "Why do AI tools make loops easier to fall into?",
            "What’s the difference between giving up and stepping out?",
        ],
        "extension": "Next time you notice a loop, try one way out from the list and note what happened. No counting or tallying needed.",
    },
    4: {
        "time": "60 minutes, or two shorter lessons",
        "script": "Everyone assumed Ruth the tortoise was late. She wasn’t. She was going the other way, at the pace the day actually needed. Today is about rhythm and rest, and about asking whose clock we are measuring ourselves against.",
        "steps": [
            ("Arrive", "5 min", ["Ask learners to notice the pace of their morning so far: fast, slow, or mixed. No sharing needed."]),
            ("The Parable: The Siblings and the Animal That Wasn’t Late", "15 min", ["It’s a longer story. Read it aloud in parts, or let pairs read sections. Ask: why do people think Ruth was late? Who was she actually helping?"]),
            ("The Principle", "10 min", ["Introduce Receive, Resonate, Release, Rest as a reflective tool. Then the five kinds of rest. Note that not every feeling needs calming straight away."]),
            ("The Practice: Your four-part day", "15–20 min", ["Breathing is an invitation. Use slow breathing with the out-breath a little longer. Offer palms-together or five-blue-things as alternatives."]),
            ("The Protocol", "5 min", ["Read it together."]),
        ],
        "discuss": [
            "“She was very brave while she cried.” What does Ruth mean?",
            "Mara came back for bread she knew she’d lost. Why do people do that?",
            "Which kind of rest do you get least of?",
        ],
        "extension": "Add one small thing to the smallest part of your four-part circle this week.",
    },
    5: {
        "time": "45–60 minutes",
        "script": "In our last module we bring it together. We’ll read about a school that doesn’t look like other schools, where sadness isn’t an error and difference isn’t a mistake. Then you’ll write a weather plan that belongs to you.",
        "steps": [
            ("Arrive", "5 min", ["Look back over the five modules briefly. Which idea has stuck?"]),
            ("The Parable: The School Beneath the Cloud", "10 min", ["Read it aloud. Ask: what does this school do that ours doesn’t? What does ours do that this one would like?"]),
            ("The Principle", "10 min", ["Getting someone’s weather wrong can harm. Capacity changes day to day. Groups and schools have weather too."]),
            ("The Practice: My weather plan", "20 min", ["Plans stay with learners. Don’t collect them."]),
            ("The Protocol and the bridge", "5–10 min", ["Read the protocol. If time allows, read The Next Photograph as a bridge to Course 3, The Art of Boundaries."]),
        ],
        "discuss": [
            "“Your quiet is a gift.” Who in your life would like to hear that?",
            "What weather is our class, or school, in this term?",
            "How can you ask for what your weather needs without having to explain why?",
        ],
        "extension": "Choose whether to share your weather plan with one person you trust. If you do, ask about theirs too.",
    },
}

BRIDGE_TEACHER = "The Next Photograph sits between this course and The Art of Boundaries. It’s about what we do with disappointment when someone else says no. Use the four questions as a discussion, and read the protocol together. Keep the focus on Bracken’s choices, not on blaming him."

JOURNAL_PROMPTS = {
    1: ["Three words for my weather today (or “pass”):", "Where is most of my weather coming from: me, between us, or around me?"],
    2: ["Something that turns my world down:", "If I could design a room that makes room for me, it would have…"],
    3: ["A kind phrase I could say to myself when I’m going round in circles:", "One way out of a loop that might work for me:"],
    4: ["The kind of rest I need most:", "Whose clock am I measuring myself against?"],
    5: ["When I’m in my stormiest weather, it helps if people…", "One thing I’d like the place I learn or work to change:"],
}

JOURNAL_CLOSING = [
    "Weather I know well:",
    "What helps:",
    "What doesn’t help:",
    "Something I’d like people to know about my weather (only if I want them to):",
    "A promise I can make about other people’s weather:",
]
