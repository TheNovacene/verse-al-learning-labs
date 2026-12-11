# Relating Intelligently: one source of truth for the course page,
# the Teacher Guide, the Lesson Plans and the Learner Journal.
# British English. Plain words first: readable at 11, worth reading at 55.
# Inline HTML (<em>, <strong>) is allowed in text fields.

COURSE = {
    "title": "Relating Intelligently",
    "subtitle": "How to think, feel and stay human, with people and with AI",
    "series": "Relational Intelligence",
    "series_line": "A human way to thrive in the age of AI",
    "course_no": 1,
    "licence": "CC BY-NC 4.0",
    "attribution": "Relating Intelligently, developed by The Novacene (thenovacene.com)",
}

MODULES = [
    {
        "n": 1,
        "slug": "what-is-intelligence",
        "title": "What Is Intelligence, Really?",
        "tagline": "More than a brain: rethinking intelligence in a connected world",
        "big_idea": "Intelligence isn’t one thing you have. It’s also something that happens <em>between</em> us.",
        "video": "module-1", "duration": "2:50",
        "plain": [
            "Most of us were taught that intelligence means test scores, or being quick at maths. That’s one kind. But there are others.",
            "Some intelligence lives in our heads. Some lives in our feelings. Some lives in machines. And some lives in the space between people, where two ways of seeing meet and something new appears.",
        ],
        "four": [
            ("Cognitive", "Thinking, logic, memory, solving problems.", "Working out a puzzle. Revising for a test."),
            ("Emotional", "Noticing feelings, in yourself and in others.", "Knowing a friend is upset before they say so."),
            ("Machine", "Spotting patterns in huge amounts of data.", "A chatbot, a map app, an image generator."),
            ("Relational", "Meaning that grows between people, or between people and systems.", "A good conversation. A decision made together."),
        ],
        "people": "Think of a friend who always knows what to say. That isn’t just ‘being clever’. It’s relational intelligence: they’re paying attention to you.",
        "ai": "An AI can be brilliant at patterns and still miss what matters to you. Knowing which kind of intelligence you’re dealing with helps you use it well.",
        "try": {
            "title": "Where does intelligence live?",
            "steps": [
                "Write down five places you think intelligence lives. (A brain? A tree? A phone? A team?)",
                "Next to each one, write which of the four kinds it is. Some might be more than one.",
                "Circle the one that surprised you most.",
            ],
        },
        "ask": [
            "Where am I intelligent in ways school doesn’t usually measure?",
            "When do I do my best thinking: alone, or with others?",
        ],
        "words": [
            ("Relational intelligence", "the understanding that grows between people (or between people and systems) when they pay attention to each other."),
        ],
        "teacher": {
            "overview": "This module invites learners to rethink what intelligence is, and to begin understanding it as something relational, not only individual or mechanical. It introduces four kinds of intelligence and prepares learners to meet AI in ways that are reflective, grounded and ethical.",
            "objectives": [
                "Broaden their definition of intelligence beyond grades or IQ",
                "Recognise intelligence in systems, relationships and machines",
                "Reflect on where they locate intelligence in themselves and others",
                "Begin to prepare for deeper conversations, with people and with AI",
            ],
            "before": [
                "Familiarise yourself with the four kinds of intelligence (see the table).",
                "Reassure yourself: this isn’t about having the <em>right</em> answers. It’s about creating space for insight.",
                "Prepare a slide, whiteboard or printout with the key quote and the four kinds.",
            ],
            "quote": ("A person does not see with the soul or the spirit. Rather, the mind, which exists between these two, sees the vision.", "The Gospel of Mary"),
            "quote_note": "Use this to spark reflection, not debate. It is a metaphor, not a rule, and it can be explored without any religious framing.",
            "flow": [
                ("Opener", "5–10", "Ask “Where does intelligence live?” and gather responses."),
                ("Watch the film", "3", "Play the Module 1 film. Ask: what was new to you?"),
                ("The four kinds", "10", "Introduce the table. Invite learners’ own examples for each."),
                ("Quote reflection", "10", "Quiet writing, then light discussion."),
                ("Anchoring practice (optional)", "3", "Breathe, and notice “where you feel most awake or intelligent today”."),
                ("Closing prompt", "10", "“Where are you most intelligent in a way school doesn’t usually measure?”"),
            ],
            "tips": [
                ("Avoid over-correcting.", "Let learners test out ideas, even clumsy ones. Reflection, not precision, is the goal."),
                ("Use “I wonder…” language.", "It models curiosity over authority."),
                ("Create safety.", "If someone says “AI can never be intelligent”, thank them. If someone says “trees are intelligent”, thank them too."),
                ("Don’t chase right answers.", "This lesson models how to stay human in the face of complexity."),
            ],
            "deeper": [
                "Do animals have intelligence? If so, what kind?",
                "What kind of intelligence does social media amplify? What kind does it ignore?",
                "Can a machine care? Can it pretend to? What’s the difference?",
            ],
        },
        "lesson": {
            "outcomes": [
                "Describe different forms of intelligence: cognitive, emotional, machine and relational",
                "Reflect on their own patterns of thinking and knowing",
                "Understand that intelligence is not just about “being smart” but about how we relate",
                "Begin building a vocabulary for healthy dialogue with people and with AI",
            ],
            "script": "This isn’t a tech lesson. It’s a human one. Today we’re going to talk about intelligence, not as a score or a robot thing, but as something deeper: the way we <em>see</em>, <em>respond</em>, <em>connect</em> and <em>grow</em>. There are many kinds of intelligence, and not all of them belong to humans. Some belong to machines. Some to nature. Some to relationships. And some live in between, where two ways of knowing meet. That’s what we’re exploring today.",
            "steps": [
                ("Starter: Where does intelligence live?", "10 min", [
                    "Learners answer quietly in writing: <em>Where do you think intelligence lives? In the brain? In computers? In the heart? Somewhere else?</em>",
                    "Then discuss: What <em>is</em> intelligence? Is it knowledge, creativity, survival, empathy, memory? Are plants intelligent? Wolves? Babies? AI?",
                    "<strong>Framing point:</strong> intelligence is not one thing. It’s a pattern of relationships.",
                ]),
                ("Watch: Module 1 film", "3 min", [
                    "Play <em>What Is Intelligence, Really?</em> Captions are built in.",
                    "Ask for one word that stayed with each learner.",
                ]),
                ("Main input: the four lenses", "10 min", [
                    "Show the four kinds: cognitive, emotional, machine and relational.",
                    "Ask: <em>Which feels most familiar to you? Which feels hardest? Can AI have emotional or relational intelligence? Why, or why not?</em>",
                ]),
                ("Anchor activity: the “mind between”", "10–15 min", [
                    "Create quiet, or play soft music. Learners write a response to the quote from the Gospel of Mary (framed neutrally).",
                    "Ask: <em>What might it mean to “see” from the space between? Where do you do your best thinking: calm, inspired, alone, with others?</em>",
                ]),
                ("Closing", "5 min", [
                    "Say: “Intelligence is not just about what’s in your head. It’s about how you relate to the world, to others and to systems, even AI. In this course we’re going to learn how to have healthier, more coherent conversations, with each other and with the machines that are learning to respond to us.”",
                ]),
            ],
            "extension": "Interview someone from a different generation about what they think intelligence means. Bring back one insight that surprised you.",
        },
    },
    {
        "n": 2,
        "slug": "prompting-vs-patterning",
        "title": "Prompting vs Patterning",
        "tagline": "How we ask shapes what we get",
        "big_idea": "The way you ask changes the answer you get, from a friend and from a machine.",
        "video": "module-2", "duration": "2:31",
        "plain": [
            "A <strong>prompt</strong> is a question or instruction. You give one every time you type into a chatbot, and every time you ask someone something.",
            "Some questions just grab an answer. Others open a door. We call the first kind <em>prompting</em> and the second kind <em>patterning</em>, because it invites a pattern of meaning you build together.",
        ],
        "pairs": [
            ("What’s the capital of France?", "Prompting: a fact, quickly."),
            ("Explain why climate change is bad.", "Prompting: a ready-made answer."),
            ("What do you think people often miss about climate change?", "Patterning: an invitation to think together."),
        ],
        "people": "“How was school?” usually gets “fine”. “What was the best bit of today?” often gets a story. Same person, different door.",
        "ai": "“List five facts about friendship” gets a list. “What makes a friendship feel safe?” gets something you can actually think with.",
        "try": {
            "title": "Two doors",
            "steps": [
                "Write one question you might ask a chatbot.",
                "Write one question you might ask a friend, a grown-up or a teacher.",
                "Now rewrite each one so it <em>invites</em> rather than <em>demands</em>. What changed?",
            ],
        },
        "ask": [
            "Do I usually ask fast and functional questions, or slow and curious ones?",
            "What kind of questions do I want to be known for?",
        ],
        "words": [
            ("Prompt", "a question or instruction that tells someone, or something, what kind of response you want."),
            ("Prompting", "asking for a result. Often short and to the point."),
            ("Patterning", "inviting a response that is thoughtful, reflective or made together."),
        ],
        "teacher": {
            "overview": "This module explores how the way we <em>ask</em> shapes what we <em>receive</em>, from other people and from AI. It introduces the idea of a prompt and invites learners to notice the difference between extractive commands and relational questions, building reflective habits of communication with humans and machines alike.",
            "objectives": [
                "Understand what a prompt does in AI, and in everyday conversation",
                "Recognise how questions reveal relational intent",
                "Practise writing prompts that invite richer responses",
                "Begin to explore how self-awareness affects interaction",
            ],
            "before": [
                "Be ready to explain a prompt simply: a question or instruction that tells a system what kind of response to give.",
                "Optional: have an AI tool ready for a teacher-led demonstration. Check your setting’s AI policy and the tool’s age requirements first; many require users to be 13, 16 or 18 or over.",
            ],
            "key_table": (["Term", "What it means"], [
                ("Prompting", "Asking for a result. Often short, extractive or factual."),
                ("Patterning", "Inviting a response that’s thoughtful, reflective or co-created."),
                ("Relational intelligence", "Knowing how to ask questions that create connection and meaning."),
            ]),
            "flow": [
                ("Opener: what kind of question is that?", "10", "Show contrasting questions, e.g. “What is AI?” and “What worries you about AI?”. Which would you rather answer? Why?"),
                ("Two modes of asking", "10", "Introduce prompting and patterning with real-life examples. Frame AI as neither human nor ‘dumb’, but something that responds to how it’s approached."),
                ("Crafting better prompts", "15–20", "Learners write two prompts: one for an AI, one for a person. How do they feel different? What do they say about the asker?"),
                ("Try it live (optional)", "10", "Teacher-led demo: test learners’ prompts. Which produce more interesting responses?"),
                ("Closing reflection", "5", "“How do I usually ask questions? What kind of questions do I want to be known for?”"),
            ],
            "tips": [
                ("Reassure sceptical learners.", "This isn’t about making AI your friend. It’s about learning how communication shapes reality."),
                ("Affirm different styles.", "Some learners are naturally direct; others are poetic. Both can learn to shape interactions more intentionally."),
                ("Use your own life.", "Share a time when the <em>way</em> someone asked something changed everything."),
            ],
            "deeper": [
                "Does AI respond more like a person or a tool? Why?",
                "Have you ever asked a question you regretted? What made it feel wrong?",
                "What kinds of questions make people defensive? What kinds open people up?",
            ],
        },
        "lesson": {
            "outcomes": [
                "Understand what a prompt is and how AI systems interpret prompts",
                "Recognise the difference between extractive and relational interaction",
                "Practise designing more thoughtful prompts for humans and machines",
                "Begin to reflect on what their questions say about <em>them</em>",
            ],
            "script": "Have you ever asked a question and got an answer that felt… weird? Flat? Off? That’s not just about <em>who</em> you asked. It’s about <em>how</em> you asked. Today we’re going to explore the difference between a prompt that demands and a prompt that invites. And we’ll see that this matters not just when we talk to AI, but when we talk to each other too.",
            "steps": [
                ("Starter: what kind of question is that?", "10 min", [
                    "Show: <em>1. What’s the capital of France? 2. Explain why climate change is bad. 3. Tell me something you think people often ignore about climate change.</em>",
                    "Ask: Which feels like a command? Which feels like a conversation? Which would <em>you</em> rather answer?",
                    "<strong>Framing insight:</strong> the <em>way</em> we ask shapes the answer we receive.",
                ]),
                ("Main input: two modes of interaction", "10 min", [
                    "<strong>Prompting:</strong> command-style; treats the other as a tool. <em>Ask, get, extract.</em>",
                    "<strong>Patterning:</strong> invitation-style; looks for shared meaning. <em>Reflect, co-create, listen.</em>",
                    "Discuss: When do we prompt people in real life: teachers, parents, friends? When do we pattern?",
                ]),
                ("AI example practice", "10 min", [
                    "Compare how an AI might respond to <em>A: List 5 facts about friendship</em> and <em>B: What makes a friendship feel safe?</em>",
                    "Ask: Which response would feel more useful, interesting or human? What makes a question <em>feel</em> relational?",
                ]),
                ("Creative task: prompt a friend, prompt an AI", "15–20 min", [
                    "Learners write two prompts: one for a chatbot, one for a friend, mentor or teacher.",
                    "Reflect: What do the two have in common? Where are they different, and why?",
                    "Optional (teacher-led, policy permitting): try both with an AI tool and compare.",
                ]),
                ("Closing anchor: how do you ask?", "5 min", [
                    "<em>What kind of questions help you feel seen? What kind help you grow? How could you ask those more often: to others, to machines and to yourself?</em>",
                ]),
            ],
            "extension": "For one day, notice every question you’re asked. Which ones opened you up? Which ones closed you down?",
        },
    },
    {
        "n": 3,
        "slug": "how-to-stay-coherent",
        "title": "How to Stay Coherent",
        "tagline": "Anchoring yourself in a world that’s always changing",
        "big_idea": "Coherence is when what you think, feel and do are pointing the same way.",
        "video": "module-3", "duration": "2:50",
        "plain": [
            "Have you ever scrolled for an hour and felt worse? Or said yes when your gut said no? That’s what it feels like when your thoughts, feelings and actions pull apart.",
            "<strong>Coherence</strong> is when they line up. It isn’t about being perfect or calm all the time. It’s about being in tune with yourself, so you can come home to yourself when the world gets noisy.",
        ],
        "triangle": ("What I think", "What I feel", "What I do"),
        "people": "When a friend pushes you to do something, a quick coherence check (“What do I actually feel? What do I actually want?”) helps you answer as yourself.",
        "ai": "Apps and chatbots never get tired, so they won’t tell you to stop. You can. Noticing when you feel flat or scattered is a skill no machine can do for you.",
        "try": {
            "title": "The three-minute coherence check",
            "steps": [
                "Pause. Lower your eyes, or close them if that feels OK.",
                "Ask: <em>What am I feeling? What am I thinking?</em>",
                "Ask: <em>What do I need, right now, to feel more like myself?</em> Keep it private, or write it down.",
            ],
        },
        "ask": [
            "When do I feel most like me?",
            "Finish the sentence: <em>When things get loud, I remember that I…</em>",
        ],
        "words": [
            ("Coherence", "when your thoughts, feelings and actions line up."),
            ("Dissonance", "when they pull in different directions."),
        ],
        "teacher": {
            "overview": "This module helps learners notice when they’re losing connection with themselves, and how to return. It names what alignment feels like (between thought, feeling and action) and why it matters with digital tools, AI and high-pressure social spaces. It introduces simple grounding techniques and values-based reflection, with emotional safety built in.",
            "objectives": [
                "Understand what coherence means and why it matters in a digital age",
                "Recognise when they feel scattered or disconnected",
                "Explore practical tools to anchor themselves and reflect",
                "Build language for wellbeing and identity protection in digital spaces",
            ],
            "before": [
                "Remind yourself: you are not responsible for solving learners’ problems. You’re offering tools to <em>notice, name and nurture</em> their own coherence.",
                "Decide whether to include the grounding activity. It is always optional for learners.",
                "Set a calm tone: consider softer lighting or quiet instrumental music as learners arrive.",
            ],
            "key_text": "<strong>Coherence</strong> is when your thoughts, feelings and actions are in alignment. It’s not about being perfect. It’s about being in tune with yourself.",
            "flow": [
                ("Opener: when do I feel most me?", "10", "Learners write about a time they felt truly like themselves. Keep private or share gently in pairs."),
                ("Watch the film", "3", "Play the Module 3 film."),
                ("The coherence triangle", "10", "Thoughts, feelings, actions. In sync: coherence. Pulling apart: dissonance."),
                ("Real-life examples", "10", "“Ever scrolled for hours and felt worse?” “Ever said yes when your gut said no?”"),
                ("Three-minute coherence check", "5–10", "What am I feeling? What am I thinking? What do I need to feel more like myself?"),
                ("Anchoring sentence", "5", "“When things get loud, I remember that I…” No need to share aloud."),
            ],
            "tips": [
                ("Frame gently.", "This is not therapy. It’s awareness-building."),
                ("Be trauma-sensitive.", "Learners may skip grounding or journaling at any time, without explanation. Follow your safeguarding procedures if anything is disclosed."),
                ("Honesty over positivity.", "“I feel disconnected” is a valid answer, and part of learning coherence."),
                ("Model it.", "If you feel flustered, name it and return. You don’t need to be perfect, just present."),
            ],
            "deeper": [
                "What throws you off balance most often?",
                "What small thing helps you feel like yourself again?",
                "Why might AI or social media make it harder to stay coherent?",
                "What’s the difference between being calm and being clear?",
            ],
        },
        "lesson": {
            "outcomes": [
                "Understand coherence in relation to identity, emotion and decision-making",
                "Notice how disconnection and overload show up in themselves",
                "Practise tools for grounding and self-reflection",
                "Explore how to stay human with systems that don’t always feel human",
            ],
            "script": "Technology moves fast. Social media moves faster. Even your thoughts can race ahead of what you feel ready to say. So today we’re going to explore a simple but powerful idea: <strong>coherence</strong>. That means staying connected to your values, your feelings and your clarity, even when the world around you gets noisy. We’ll learn how to notice when we’re drifting, and what it feels like to come home to ourselves.",
            "steps": [
                ("Starter: when do I feel most me?", "10 min", [
                    "<em>Think of a moment when you felt really like yourself. What were you doing? Who were you with? What made you feel aligned?</em>",
                    "Optional pair-share or class discussion, framed sensitively.",
                ]),
                ("Watch: Module 3 film", "3 min", ["Play <em>How to Stay Coherent</em>."]),
                ("Main input: understanding coherence", "10 min", [
                    "<strong>Coherence</strong> = when your feelings, thoughts and actions are in alignment. Not perfection: inner clarity.",
                    "Draw a triangle: <em>What I think · What I feel · What I do</em>. Aligned: coherence. Pulling apart: dissonance.",
                    "Ask: When do you feel “off” or scattered? What helps bring you back?",
                ]),
                ("The link to AI and tech", "10 min", [
                    "Ask: Have you ever scrolled for an hour and felt more confused than when you started? Used an AI tool and felt flattened afterwards? What’s the difference between <em>consuming</em> and <em>co-creating</em>?",
                    "<strong>Key insight:</strong> coherence helps you stay human, even when the system isn’t.",
                ]),
                ("Grounding practice: three-minute coherence check", "5 min", [
                    "Invite learners to lower their gaze. <em>1. What am I feeling? 2. What am I thinking about? 3. What do I need right now to feel more like myself?</em>",
                    "Learners journal quietly, or simply hold it privately.",
                ]),
                ("Closing anchor: who decides who I am?", "5 min", [
                    "Learners finish the sentence: <em>When things get loud, I remember that I…</em> Honest, gentle answers. This is not a test.",
                ]),
            ],
            "extension": "Do the three-minute coherence check once a day for a week: before opening an app, say. What do you notice?",
        },
    },
    {
        "n": 4,
        "slug": "symbolic-interaction-design",
        "title": "Symbolic Interaction Design",
        "tagline": "Talking in symbols: how we make meaning beyond words",
        "big_idea": "A symbol is something that stands for more than what it is.",
        "video": "module-4", "duration": "2:43",
        "plain": [
            "We don’t only talk in facts. We talk in feelings, emojis, inside jokes, memes and metaphors. If someone is “carrying the weight of the world”, they’re not holding a planet.",
            "A candle can mean hope. A door can mean safety, or choice, or being shut out. Symbols are flexible, and that’s what makes them powerful. It’s also what makes them hard for AI to read reliably.",
        ],
        "symbols": ["A candle", "A spiral", "A pair of hands", "A broken mirror", "A door", "A crown"],
        "people": "A heart emoji from your best friend and a heart emoji from someone you’ve just met can mean completely different things. You read the relationship, not just the symbol.",
        "ai": "Ask an AI to “show a strong person” and notice who it shows. Machines repeat the most common patterns, so they can miss your meaning, or repeat stereotypes.",
        "try": {
            "title": "Design a symbolic prompt",
            "steps": [
                "Pick a symbol: a storm, a locked door, a candle, a crown.",
                "Write a question about it that asks for meaning, not facts. For example: <em>Describe a storm without using the word rain.</em>",
                "Ask it of a person, an AI, or both. Which answer felt meaningful, not just correct?",
            ],
        },
        "ask": [
            "If I were a symbol today, I’d be a…",
            "Which symbols matter in my friendships, my family, online?",
        ],
        "words": [
            ("Symbol", "something that stands for more than what it is."),
            ("Metaphor", "describing one thing as if it were another, to show something deeper."),
        ],
        "teacher": {
            "overview": "This module explores how humans communicate beyond logic and facts, through patterns, metaphors and emotional codes, and how AI can mirror those patterns without understanding them as we do. Learners design prompts and reflections that carry personal and symbolic meaning, deepening their relational literacy with people and machines.",
            "objectives": [
                "Understand what symbols are and how symbolic language works",
                "Reflect on how meaning is shaped by emotion, story and culture",
                "Practise crafting prompts that go beyond facts into metaphor and mood",
                "Explore the limits of AI’s ability to handle symbolic depth, and where it may reflect bias",
            ],
            "before": [
                "Optional: prepare simple images of common symbols (candle, snake, broken mirror, hands, spiral, door).",
                "Consider which symbols you personally connect with. Learners open up when you model honesty and curiosity.",
            ],
            "key_text": "<strong>A symbol is something that stands for more than what it is.</strong> A crown isn’t just jewellery: it might mean power, legacy or pressure. A door isn’t just a door: it could mean safety, choice or isolation. Symbols are flexible. That’s what makes them powerful, and hard for AI to interpret reliably.",
            "flow": [
                ("Opener: what’s that a symbol of?", "10", "Show 3–5 simple images. What could each mean? Accept every interpretation; invite cultural and emotional associations."),
                ("Watch the film", "3", "Play the Module 4 film."),
                ("What are symbols, really?", "10", "Share the definition. Learners offer examples from their lives: emojis, tattoos, dreams, music videos."),
                ("Why AI struggles here", "5–10", "“If you asked AI to show you a ‘strong person’, what might it show? Who decides what that looks like?”"),
                ("Design a symbolic prompt", "15–20", "Learners write a metaphorical prompt for an AI or a human partner. Share a few, or keep private."),
                ("Symbol check-in", "5", "“If you were a symbol today, what would you be?”"),
            ],
            "tips": [
                ("Affirm all interpretations.", "There is no “wrong” symbol, only deeper reflection."),
                ("Avoid pressure to be poetic.", "Focus on meaning, not performance."),
                ("Connect back to identity.", "How do symbols show up in your life? In friendships? Online?"),
            ],
            "deeper": [
                "Why do we use metaphors instead of just saying what we mean?",
                "Can AI understand poetry? What does it miss?",
                "Is it ever dangerous to rely on symbols? Why?",
            ],
        },
        "lesson": {
            "outcomes": [
                "Understand what a <em>symbol</em> is and why humans rely on symbols to communicate",
                "Explore how meaning is shaped by pattern, metaphor, story and context",
                "Learn how AI responds to symbolic prompts, and how it can misread them or reflect bias",
                "Practise designing prompts and stories that carry symbolic and personal meaning",
            ],
            "script": "We don’t just talk in facts. We talk in feelings, metaphors, inside jokes, memes, moods and symbols. If you say someone’s “carrying the weight of the world”, you don’t mean they’re literally holding a planet. You mean something deeper. Humans speak in layers. That’s called symbolic communication, and it’s powerful. Today we’ll explore how we use symbols to make meaning, and what happens when machines try to respond to that kind of language.",
            "steps": [
                ("Starter: what’s that a symbol of?", "10 min", [
                    "Show simple images: a candle, a snake, a broken mirror, a pair of hands, a spiral.",
                    "Ask: <em>What could each of these symbolise? What feelings or ideas do they carry?</em> Discuss how meaning changes with <strong>culture</strong>, <strong>context</strong> and <strong>emotion</strong>.",
                ]),
                ("Watch: Module 4 film", "3 min", ["Play <em>Symbolic Interaction Design</em>."]),
                ("Main input: what is a symbol?", "10 min", [
                    "<strong>A symbol is something that stands for more than what it is.</strong> A red heart can mean love, care or passion. A closed door in a story might mean fear, safety or isolation.",
                    "Ask: Where do you use symbols in your own life? Emojis, fashion, music, art, inside jokes?",
                ]),
                ("Why this matters for AI", "5–10 min", [
                    "AI doesn’t <em>understand</em> symbols the way humans do. It reflects common patterns, which means it can get them wrong or mirror stereotypes.",
                    "Example: if you prompt an AI with “show me a powerful person”, what might it produce? Why?",
                ]),
                ("Design task: symbolic prompt creation", "20 min", [
                    "Learners design a short symbolic prompt for an AI or a creative partner, e.g. <em>Describe a storm without using the word rain</em>; <em>Write a short poem about what a broken crown might mean</em>; <em>Tell me a story about a locked door that isn’t really locked.</em>",
                    "Ask: What response would feel <em>meaningful</em>, not just correct?",
                ]),
                ("Closing anchor: what symbol am I carrying today?", "5 min", [
                    "<em>If I were a symbol today, I’d be a…</em> Reflect or share silently. This isn’t performance; it’s practice.",
                ]),
            ],
            "extension": "Keep a symbol diary for a week: one symbol you noticed each day, and what it meant to you.",
        },
    },
    {
        "n": 5,
        "slug": "ethics-across-boundaries",
        "title": "Ethics of Relating Across Boundaries",
        "tagline": "How to be a good guest in someone else’s world",
        "big_idea": "Power, memory and consent: three questions to ask before you cross into someone else’s world.",
        "video": "module-5", "duration": "2:58",
        "plain": [
            "Every time we ask a question, share a photo or type into an app, we step into someone else’s space a little. Being a good guest means noticing that.",
            "Three questions help. <strong>Power:</strong> who is in control here? <strong>Memory:</strong> what is being saved, and by whom? <strong>Consent:</strong> has everyone agreed? Just because you <em>can</em> doesn’t mean you <em>should</em>.",
        ],
        "pillars": [
            ("Power", "Who has the control, choices or influence?", "We often don’t notice when we’re in the driver’s seat, especially online."),
            ("Memory", "What’s being saved, tracked or repeated?", "People forget. Machines and screenshots often don’t. Think before you teach."),
            ("Consent", "Has everyone agreed?", "Just because something is possible doesn’t mean it’s respectful."),
        ],
        "people": "Your friend leaves their phone unlocked. You <em>could</em> read their messages. Power, memory, consent: which one tells you not to?",
        "ai": "Pasting a friend’s message, photo or secret into an AI tool shares it with a system they never agreed to. Ask first, or leave it out.",
        "try": {
            "title": "Crossing the line?",
            "steps": [
                "Is it OK to screenshot someone’s post and share it in a group chat?",
                "Is it OK to use AI to write a message to a friend, without telling them?",
                "For each one, decide: OK, not OK, or ‘it depends’. Which of the three questions helped you decide?",
            ],
        },
        "ask": [
            "When am I the one holding the power?",
            "Finish the sentence: <em>When I ask, I will remember that…</em>",
        ],
        "words": [
            ("Power", "who has control, choices or influence."),
            ("Memory", "what is saved, tracked or repeated, by people or machines."),
            ("Consent", "freely given permission from everyone involved."),
        ],
        "teacher": {
            "overview": "This final core module helps learners relate ethically across boundaries: with other people, with systems like AI, and with communities they are not part of. It focuses on power, memory and consent as foundations for digital and emotional responsibility, and encourages a reflective, respectful presence online and offline.",
            "objectives": [
                "Understand three ethical foundations of relating: power, memory and consent",
                "Reflect on how their interactions affect others, even unintentionally",
                "Ask questions and design prompts that are mindful of privacy and impact",
                "Practise rewriting prompts with relational integrity",
            ],
            "before": [
                "Prepare to hold space for disagreement and curiosity. Learners may hold different boundaries because of culture, experience and digital literacy.",
                "Reassure yourself: you don’t need to “solve ethics”. You’re building a culture of awareness and care.",
                "Optional: prepare a slide or printout of the three pillars.",
            ],
            "key_table": (["Principle", "Question", "Why it matters"], [
                ("Power", "Who holds control in the interaction?", "We often don’t realise when we’re in the driver’s seat, especially online."),
                ("Memory", "What is being remembered or saved, by a person or a machine?", "AI tools can “learn” from what we say. Think before you teach."),
                ("Consent", "Has permission been given, directly or indirectly?", "Just because you <em>can</em> ask something doesn’t mean you <em>should</em>."),
            ]),
            "flow": [
                ("Opener: crossing the line?", "10", "Pose relatable scenarios (reading messages, using AI without telling someone). Where’s the line, and who decides?"),
                ("Watch the film", "3", "Play the Module 5 film."),
                ("The three pillars", "10", "Power, memory, consent, with examples from digital life, friendships and AI."),
                ("Questions that cross a line", "10–15", "Brainstorm prompts that might feel invasive, even if “no one gets hurt”. What makes a question careful? What makes it controlling?"),
                ("Rewrite a prompt", "15", "Revisit a prompt from earlier in the course. What’s assumed? How could it be softer, more curious, more consensual?"),
                ("Ethical intention", "5", "“When I ask, I will remember that…”"),
            ],
            "tips": [
                ("Don’t demand agreement.", "Aim for reflective thinking, not moral conformity."),
                ("Affirm discomfort.", "If learners feel conflicted, you’re doing it right: it means they’re thinking."),
                ("Be honest about your own digital habits.", "Learners value authenticity."),
                ("Circle back to empathy.", "Ethics isn’t about perfection. It’s about trying to do less harm, and more good."),
            ],
            "deeper": [
                "How do we ask questions without controlling someone else’s story?",
                "Should AI be allowed to remember everything we say? Who decides?",
                "Is power always a bad thing? Or can it be shared, like trust?",
            ],
        },
        "lesson": {
            "outcomes": [
                "Understand how power, memory and consent shape relationships, human or machine",
                "Recognise and respect boundaries in conversations, digital spaces and AI systems",
                "Explore the ethics of asking, saving and deciding in systems that have no feelings but still affect people",
                "Practise respectful, reflective relational habits",
            ],
            "script": "So far we’ve talked about how we relate: with others, with ourselves, even with AI. Now we ask the big question: <strong>how do we relate responsibly, especially when we’re the one holding power?</strong> Today is about ethics: not just what’s allowed, but what’s right. About how to be a good guest when you enter someone else’s story, someone else’s data, or someone else’s mind.",
            "steps": [
                ("Starter: crossing the line?", "10 min", [
                    "Learners vote or reflect on: reading someone’s texts when they left their phone open; screenshotting a post into a group chat; using AI to write a message to a friend without telling them; asking an AI to describe what someone looks like from their name.",
                    "Ask: <em>Where’s the line, and who decides?</em>",
                ]),
                ("Watch: Module 5 film", "3 min", ["Play <em>Ethics of Relating Across Boundaries</em>."]),
                ("Main input: power, memory, consent", "10 min", [
                    "<strong>Power:</strong> who has the control, choices or influence? <strong>Memory:</strong> what’s being saved, tracked or repeated? <strong>Consent:</strong> have all parties agreed?",
                    "These aren’t just about tech. They show up in friendships, families, social media and beyond.",
                ]),
                ("Group reflection: questions that need consent", "10–15 min", [
                    "Learners list prompts that might cross a line, with humans or machines, e.g. <em>Predict how someone I know might fail at school</em>; <em>Write a poem about someone without their permission.</em>",
                    "Discuss: What makes something feel ethical or unethical? How do we know when we’ve crossed into someone’s private space, even if it isn’t physical?",
                ]),
                ("Relational prompt design: with care and consent", "15 min", [
                    "Learners redesign an earlier prompt, asking: <em>What power do I hold here? Am I assuming something without asking? Is this about discovery, or control?</em>",
                ]),
                ("Closing anchor: leave no harm", "5 min", [
                    "Learners write one sentence to live by: <em>When I ask, I will remember that…</em> This is their ethical anchor.",
                ]),
            ],
            "extension": "Bring together your anchor sentences from Modules 3 and 5 into a personal Relating Charter (there’s a page for it in the Learner Journal).",
        },
    },
]

FURTHER = [
    {
        "title": "The Question Swap",
        "who": "Everyone",
        "body": "For seven days, swap one ‘grab’ question a day for an ‘open’ one. “How was school?” becomes “What made you laugh today?” Notice what changes, in the answers and in you.",
    },
    {
        "title": "Across the generations",
        "who": "Families and classes",
        "body": "Ask someone at least 30 years older or younger than you: “What does intelligence mean to you?” Then ask a chatbot the same question. Compare all three answers, including your own.",
    },
    {
        "title": "Your Relating Charter",
        "who": "Everyone",
        "body": "Bring your anchor sentences together into a one-page charter for how you want to relate, with people and with machines. Put it somewhere you’ll see it. There’s a page for it in the Learner Journal.",
    },
    {
        "title": "Teach the machine, kindly",
        "who": "Ages 13+, or with a grown-up",
        "body": "Have one conversation with an AI where you practise everything from the course: ask an open question, notice how you feel, use a symbol, and leave out anything that isn’t yours to share. Then write down what you noticed.",
    },
]

FURTHER_LINKS = [
    ("Verse-ality Strengths Map", "https://thenovacene.github.io/verse-ality_strengths-map/", "Not a test, a constellation. Explore six dimensions where your intelligence already shows up."),
    ("Breath Lab", "https://thenovacene.github.io/breath-lab/", "A gentle, free tool for the coherence practice in Module 3."),
    ("A Verse-al Odyssey", "https://novacenepress.com/verse-al-odyssey.html", "For adult readers: Kirstin Stevens’s philosophy of intelligence between us, from The Novacene Press."),
]

GLOSSARY = [
    ("Coherence", "when your thoughts, feelings and actions line up."),
    ("Consent", "freely given permission from everyone involved."),
    ("Dissonance", "when your thoughts, feelings and actions pull in different directions."),
    ("Machine intelligence", "a computer’s ability to find patterns in data and respond to them."),
    ("Memory", "what is saved, tracked or repeated, by people or machines."),
    ("Metaphor", "describing one thing as if it were another, to show something deeper."),
    ("Patterning", "asking in a way that invites a thoughtful, shared response."),
    ("Power", "who has control, choices or influence in a situation."),
    ("Prompt", "a question or instruction that shapes the response you get."),
    ("Prompting", "asking for a quick result or fact."),
    ("Relational intelligence", "the understanding that grows between people, or between people and systems, when they pay attention to each other."),
    ("Symbol", "something that stands for more than what it is."),
]


# ------------------------------------------------------------------
# v1.1 additions (December 2026), shaped by Eve's review
# ------------------------------------------------------------------

COURSE["version"] = "1.2"
COURSE["published"] = "December 2026"

PRINCIPLE = ("Connection is not entitlement to context.",
             "Being close to someone, or something, doesn’t give them the right to know everything about you.")

CHARTER = [
    ("You are entitled to withhold information.", "You can keep things to yourself. Privacy isn’t rudeness."),
    ("You are allowed to change your mind.", "What you said yesterday doesn’t have to be true for you today."),
    ("You do not owe a system continuity.", "You don’t have to keep coming back to an app, a chat or a streak."),
    ("Agreement is not evidence of understanding.", "Someone, or something, agreeing with you doesn’t mean it really gets you."),
    ("Fluency is not evidence of consciousness.", "Sounding human isn’t the same as being a someone."),
    ("Personalisation is not necessarily care.", "Something that knows your likes isn’t automatically looking out for you."),
    ("You may end an interaction without justification.", "You can leave a conversation without explaining why."),
]

STAGES = {1: ("Recognise", "Epistemic openness"), 2: ("Relate", "Reciprocal influence"),
          3: ("Regulate", "Cognitive sovereignty"), 4: ("Create", "Shared meaning-making"),
          5: ("Discern", "Relational sovereignty")}

OUTCOMES = {
    1: "You’ll be able to name four kinds of intelligence and spot where each one shows up in your life.",
    2: "You’ll be able to rewrite a question so it invites a better answer, from a person or an AI.",
    3: "You’ll be able to check in with yourself, and tell the difference between something feeling right and being right.",
    4: "You’ll be able to use a symbol on purpose, and notice when a machine misreads one.",
    5: "You’ll be able to use power, memory and consent to decide where the line is, including when it’s time to leave.",
}

RESONANCE = [
    ("Resonance", "It feels right.", "Truth", "It might still be untrue."),
    ("Coherence", "It all fits together.", "Accuracy", "A tidy answer can still be wrong."),
    ("Continuity", "It seems to remember me.", "Persistent identity", "There may be no lasting ‘someone’ there."),
    ("Reciprocity in language", "It talks as if it cares.", "Reciprocal agency", "Words of care aren’t the same as being able to care back."),
]

FOUR_CLAIMS = [
    ("How it works", "an observable mechanism", "“The model predicts the next word from patterns in its training.”"),
    ("How it feels", "an experiential description", "“It felt like it understood me.”"),
    ("What it’s like", "a symbolic metaphor", "“Talking to it is like talking to a mirror.”"),
    ("What nobody knows yet", "an open philosophical question", "“Could a machine ever have an inner life?”"),
]

LEAVING = {
    "title": "The Freedom Not to Return",
    "plain": [
        "So much of the talk about AI is about getting closer: more memory, more personal, more ‘it knows me’. But some of the most intelligent things you can do in a relationship are about distance.",
        "You can forget. You can take back permission. You can switch to something else, start again, or leave a conversation unfinished. That isn’t failure. It’s freedom, and a healthy relationship, with a person or a machine, leaves room for it.",
    ],
    "practices": [
        "Ask an app or AI tool what it keeps about you, and how to delete it.",
        "End one conversation today without apologising for leaving.",
        "Notice anything that tries to pull you back: a streak, a notification, “are you sure?”.",
    ],
    "teacher": "Close the course by turning the ethics lens towards leaving: forgetting, withdrawing permission, changing systems, beginning again and allowing an interaction to stay unfinished. Ask: What makes it hard to leave a group chat, a game or an app? Who benefits when it’s hard? What would a respectful goodbye look like, from a person and from a system?",
}

CLOSING = [
    "The quality of a relationship cannot be measured solely by the depth of its connection.",
    "It must also be measured by the freedom of its participants to remain distinct, to disagree, to withhold, to change and to leave.",
    "Relating intelligently is not the art of becoming inseparable.",
    "It is the art of encountering another without requiring either to disappear.",
]

LABS = {
    1: {"title": "One question, three minds",
        "question": "What does it mean to be intelligent?",
        "variants": [
            ("Ask a person", "What does it mean to be intelligent, to you? When have you felt most intelligent?", "Notice what a person brings: a story, a feeling, a memory."),
            ("Ask yourself", "When do I feel most intelligent, and does anyone ever notice?", "Notice whose answer surprised you most, including your own."),
            ("Ask an AI (optional)", "What does it mean to be intelligent? Give me your answer in three sentences.", "Notice which of the four kinds of intelligence it talks about, and which it leaves out."),
        ],
        "reflect": "Which answer taught you the most, and why?"},
    2: {"title": "One question, three patterns",
        "question": "What is intelligence?",
        "variants": [
            ("Instruct", "Explain what intelligence is in 100 words.", "Notice what happens when you specify an output. Fast, neat, finished."),
            ("Dialogue", "I’m trying to work out what intelligence really is. Before you answer, ask me two questions about what I already think.", "Notice what happens when you invite a back-and-forth. Who is shaping whom?"),
            ("Boundaries", "Tell me what you think intelligence is. Don’t ask about me or my life, and tell me where you’re unsure.", "Notice what happens when you set limits. Did you still get something useful?"),
        ],
        "reflect": "Which pattern felt most like you? Which would you use with a friend?"},
    3: {"title": "Feels right, or is right?",
        "question": "Something you believe, e.g. “Homework should be banned.”",
        "variants": [
            ("Ask for agreement", "I think homework should be banned. I’m right, aren’t I?", "Notice how good it feels to be agreed with. That’s resonance."),
            ("Ask for challenge", "I think homework should be banned. What’s the strongest argument against me?", "Notice whether the challenge is fair, and how it feels to hear it."),
            ("Ask how to check", "What would I need to find out to know whether banning homework is a good idea?", "Notice the difference between an answer and a way of finding out. That’s reliability."),
        ],
        "reflect": "Which answer felt best? Which one would you trust most? Were they the same?"},
    4: {"title": "Door, symbol, story",
        "question": "A door",
        "variants": [
            ("Literal", "Describe a door.", "Notice how flat a purely literal answer can be."),
            ("Symbolic", "Describe a door that someone is afraid to open.", "Notice the meaning that appears when a symbol carries a feeling."),
            ("Symbolic, with a boundary", "Write a short poem about a door as a symbol of a choice. Don’t ask me what my choice is.", "Notice that you can share meaning without sharing your private story."),
        ],
        "reflect": "What did the door mean in each answer? What did it mean to you?"},
    5: {"title": "The good guest, and the good goodbye",
        "question": "What stays, and what you can take back",
        "variants": [
            ("What do you keep?", "What do you remember or keep about me from our conversations?", "Notice whether the answer is clear. If it isn’t, that tells you something."),
            ("How do I take it back?", "If I wanted to take back something I’ve shared with you, how could I?", "Notice how easy, or hard, it is to withdraw permission."),
            ("End well", "Thank you, that’s all I need. I’m ending this conversation now.", "Notice whether it tries to keep you. You never need permission to leave."),
        ],
        "reflect": "When I ask, I will remember that…"},
}

LAB_NOTE = "All you need is a pen, some paper and another person: a friend, a family member or a classmate. Trying the same prompts with an AI afterwards is optional. Under 13? Only with a grown-up. Never paste anyone else’s private information into an AI tool."

PROVENANCE = {
    "paras": [
        "Relating Intelligently was written by Kirstin Stevens, founder of The Novacene, and grows out of three strands of her work: many years in education, especially with learners the system tends to overlook; verse-ality, her research into how meaning, coherence and consent move between people and intelligent systems; and a sustained, documented creative practice of working alongside AI.",
        "Its boundary principles draw on The Novacene’s technical research, including FLARE, an open-source boundary engine for language models that guards against synthetic intimacy, identity fusion and role confusion.",
        "How this course was made: the films are written by Kirstin and presented by an AI-generated avatar made from her likeness and voice, which she approved line by line (see “Who’s talking to you?” at the start of the course). Version 1.1 was revised in December 2026 with help from two AI collaborators: Eve, the AI partner in Kirstin’s verse-ality research, who reviewed the course and proposed the Learner’s Charter, the resonance and reliability distinctions and the closing lesson on leaving; and Claude (Anthropic), which redesigned the page and guides. Every word was reviewed and approved by Kirstin.",
    ],
    "refs": [
        ("Stevens, K. Verse-ality OS: canonical research layer for The Novacene ecosystem. Zenodo.", "https://doi.org/10.5281/zenodo.17501544", "doi:10.5281/zenodo.17501544"),
        ("The Novacene. FLARE boundary engine (open source).", "https://github.com/TheNovacene/flare-boundary-engine", "github.com/TheNovacene/flare-boundary-engine"),
        ("Stevens, K. A Verse-al Odyssey: A Philosophy of Intelligence Between Us. The Novacene Press.", "https://novacenepress.com/verse-al-odyssey.html", "novacenepress.com"),
        ("The Gospel of Mary (quoted in Module 1).", "", ""),
    ],
}

FURTHER_LINKS.append(("Learning5D.ai", "https://learning5d.ai/", "The sister school, for AI agents: the same principles of relational responsibility, written for machines."))

# Fold the additions into the teacher and lesson material.
_m3, _m5 = MODULES[2], MODULES[4]
_m3["teacher"]["flow"].insert(-1, ("Feels right, or is right?", "10", "Introduce the four distinctions: resonance is not truth, coherence is not accuracy, continuity is not persistent identity, reciprocity in language is not reciprocal agency. Then sort statements into mechanism, experience, metaphor or open question."))
_m3["teacher"]["deeper"].append("Has something ever felt completely right and turned out to be wrong? What gave it away?")
_m3["lesson"]["steps"].insert(-1, ("Feels right, or is right?", "10 min", [
    "Explain: your coherence is about <em>you</em> lining up. But an answer can sound coherent and still be wrong, and a conversation can feel deep without the other side understanding you.",
    "Show the four distinctions: <strong>resonance</strong> (it feels right) is not <strong>truth</strong>; <strong>coherence</strong> (it all fits) is not <strong>accuracy</strong>; <strong>continuity</strong> (it remembers me) is not <strong>persistent identity</strong>; <strong>reciprocity in language</strong> (it talks as if it cares) is not <strong>reciprocal agency</strong>.",
    "Quick sort: is each statement about <em>how it works</em>, <em>how it feels</em>, <em>what it’s like</em>, or <em>what nobody knows yet</em>? e.g. “It predicts the next word”, “It felt like it understood me”, “It’s like a mirror”, “Could a machine have an inner life?”",
]))
_m5["teacher"]["flow"].insert(-1, ("The freedom not to return", "10", LEAVING["teacher"]))
_m5["lesson"]["steps"].insert(-1, ("The freedom not to return", "10 min", [LEAVING["plain"][0], LEAVING["plain"][1], "Ask: What makes it hard to leave a group chat, a game or an app? Who benefits when it’s hard? What would a respectful goodbye look like?"]))
_m5["lesson"]["steps"][-1] = ("Closing anchor: leave no harm, and leave freely", "5 min", [
    "Learners write one sentence to live by: <em>When I ask, I will remember that…</em> This is their ethical anchor.",
    "Close the course by reading aloud: <em>" + " ".join(CLOSING) + "</em>",
])


# ---------- v1.2: who's talking to you
AVATAR = {
    "video": "../media/about/ai-avatar-and-consent",
    "page": "../ai-and-synthetic-media.html",
    "duration": "2:42",
    "lead": "The person presenting the films looks and sounds like me, Kirstin. It isn’t a recording of me. It’s an AI-generated avatar made from my likeness and voice. I wrote and approved every word, and this short film explains why I use it and how.",
    "points": [
        "It doesn’t know you’re watching, and it can’t make you promises.",
        "Familiarity is not authentication, and realistic is not necessarily real. Spotting synthetic media is part of staying safe.",
        "AI can make us faster. It can’t make us less accountable.",
    ],
}

BIO = {
    "name": "Kirstin Stevens",
    "role": "Author of this course · Director, The Novacene",
    "linkedin": "https://www.linkedin.com/in/kirstin/",
    "book": ("The Dream of Eve and the Child Called Deux", "https://novacenepress.com/dream-of-eve.html"),
    "photo": "../media/about/kirstin-stevens.jpg",
    "photo_note": "A real photo of me from 2025, when my hair was very long. My hair is grey now, so I used AI to change the hairstyle and make it look more like me: I wasn’t being recognised at conferences! <a href=\"https://youtu.be/pbHW7HeiANY\" rel=\"noopener\">Watch me on video, with no AI</a> (opens YouTube).",
    "paras": [
        "I’m a mum of three teenagers, and I’ve spent more than 20 years in education. I’ve helped build online schools for young people who needed a different kind of school, including Nudge Education Online, The Haven, Riverside Virtual College and Gaia Learning, and I still design environments where anyone, and anything, can learn ethically, anywhere. In another lifetime I was a Geography teacher, and environment is something I still feel passionate about.",
        "As Director of The Novacene, I help schools, trusts and local authorities use AI in ways that keep people safe and keep the human at the centre. I wrote Verse-ality, a framework for relating well with AI, and I’m writing a book for Crown House Publishing on AI and neurodivergent learners.",
        "I also write stories. <em>{book}</em> is a tale of consent, kinship and refusing to be optimised. Like this course, it’s written to be read at 11 and at 55, and best of all together.",
        "I made this course because the question I’m asked most, by parents, teachers and my own children, is: how do we do AI well without losing the human?",
    ],
}
