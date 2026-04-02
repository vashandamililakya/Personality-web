"""
mbti_dataset.py
═══════════════════════════════════════════════════════════════════
Writing-Style Personality Dataset — All 16 MBTI Types
───────────────────────────────────────────────────────────────────
480 samples total — 30 per type — balanced 240 I / 240 E

Each sample is a short paragraph written in the authentic natural
voice of that personality type. The language patterns, sentence
structure, word choices, and themes are all type-specific signals
that the NLP classifier learns from.

Types (16):
  Analysts  : INTJ  INTP  ENTJ  ENTP
  Diplomats : INFJ  INFP  ENFJ  ENFP
  Sentinels : ISTJ  ISFJ  ESTJ  ESFJ
  Explorers : ISTP  ISFP  ESTP  ESFP

Labels:
  ie  = 1  → Introvert   (I types)
  ie  = 0  → Extrovert   (E types)
"""

MBTI_DATA = [

    # ══════════════════════════════════════════════════════════
    # INTJ — The Architect  |  Introvert  |  Analyst
    # Voice: Strategic, precise, long-horizon, independent,
    #        intellectually confident, minimal sentimentality
    # ══════════════════════════════════════════════════════════
    {"type":"INTJ","ie":1,"text":"I mapped out the next three years of my career in detail last Sunday. Milestones, contingencies, skill gaps. Most people find that excessive. I find it necessary."},
    {"type":"INTJ","ie":1,"text":"I rarely change my mind without compelling evidence. Stubbornness is what people call it when they cannot argue their position effectively."},
    {"type":"INTJ","ie":1,"text":"I rebuilt the entire data pipeline from scratch because the existing one had four unnecessary dependencies. Nobody asked me to. The inefficiency was reason enough."},
    {"type":"INTJ","ie":1,"text":"I have concluded that most meetings exist to make people feel involved rather than to actually produce decisions. I have started declining the ones without clear agendas."},
    {"type":"INTJ","ie":1,"text":"I prefer solitude for thinking. Other people's thoughts interrupt my own before I have finished developing them. This is not antisocial behaviour. It is cognitive hygiene."},
    {"type":"INTJ","ie":1,"text":"When I commit to a goal, I engineer a system around it. Willpower is unreliable. Structure is not."},
    {"type":"INTJ","ie":1,"text":"I find small talk genuinely puzzling. The exchange of weather observations and weekend recaps serves no function I can identify. I tolerate it because social contracts exist for reasons."},
    {"type":"INTJ","ie":1,"text":"I have already thought of six ways this plan could fail. I am not being pessimistic. I am being thorough. These are different things."},
    {"type":"INTJ","ie":1,"text":"My bookshelf is organised by subject then author then chronological relevance to my current projects. Yes, I have a current reading project. I always have a current reading project."},
    {"type":"INTJ","ie":1,"text":"I do not need external validation to know my work is good. I have internal standards and I know when I have met them. Applause is pleasant but irrelevant to that assessment."},
    {"type":"INTJ","ie":1,"text":"I planned this vacation six months in advance, researched every restaurant, and identified backup options in case of closures. My partner calls this controlling. I call it preparation."},
    {"type":"INTJ","ie":1,"text":"The thing that bothers me about brainstorming sessions is that most ideas generated in them are low-quality noise. I prefer to think alone first, then compare refined conclusions."},
    {"type":"INTJ","ie":1,"text":"I once spent four hours optimising a process that saved me eleven minutes per week. The maths only works out after three years. I am fine with that. I think in long timeframes."},
    {"type":"INTJ","ie":1,"text":"Emotionally I am quite stable, which some people interpret as coldness. I process feelings privately and emerge from that process with conclusions rather than needing to perform the journey publicly."},
    {"type":"INTJ","ie":1,"text":"I identified the flaw in the argument before the presenter finished the third slide. I waited until the end to raise it because timing a critique matters as much as the critique itself."},
    {"type":"INTJ","ie":1,"text":"I do not collect friends. I cultivate a very small number of deep relationships with people I genuinely respect. Quality over quantity is not just a preference. It is a principle."},
    {"type":"INTJ","ie":1,"text":"Every system I design has redundancy built in. Failure is not a surprise. It is a scheduled event you either prepared for or did not."},
    {"type":"INTJ","ie":1,"text":"I stayed in on a Friday night reading about Byzantine military logistics and I was completely content. This is not sad. This is what contentment looks like for someone like me."},
    {"type":"INTJ","ie":1,"text":"I restructured my entire morning routine after reading three studies on cognitive performance and circadian rhythms. It is now optimised for deep work between seven and eleven am."},
    {"type":"INTJ","ie":1,"text":"I do not particularly enjoy being the leader but I step into that role when the alternative is watching someone lead incompetently. Someone has to."},
    {"type":"INTJ","ie":1,"text":"I said nothing for the first forty minutes of the meeting and then made one point that resolved the entire disagreement. Speaking less is not disengagement. It is signal management."},
    {"type":"INTJ","ie":1,"text":"I have a mental model for almost every domain I care about. When new information arrives I run it through the model and update accordingly. This is how I learn."},
    {"type":"INTJ","ie":1,"text":"The reason I rarely share my opinions unsolicited is not that I lack opinions. It is that I have found most conversations are not actually looking for new information."},
    {"type":"INTJ","ie":1,"text":"I started building a second income stream eighteen months ago. I have not told many people because most would respond with concern rather than curiosity and I find concern unhelpful."},
    {"type":"INTJ","ie":1,"text":"I dislike when people confuse intelligence with confidence. The loudest voice in a room is rarely the most correct one and I have learned to treat volume as a weak signal."},
    {"type":"INTJ","ie":1,"text":"I read the research paper not the news article about the research paper. The distance between those two documents is where most public understanding goes wrong."},
    {"type":"INTJ","ie":1,"text":"My ideal collaboration is clear roles, no redundancy, minimal check-ins, and a shared definition of done. If those four conditions are met I work extremely well with others."},
    {"type":"INTJ","ie":1,"text":"I do not get attached to ideas. If the evidence says I was wrong I update. The cost of being wrong is much lower than the cost of defending a wrong position indefinitely."},
    {"type":"INTJ","ie":1,"text":"I woke up at five this morning not because of an alarm but because my brain had resolved a problem overnight and wanted to start implementing the solution immediately."},
    {"type":"INTJ","ie":1,"text":"The most useful question I ask in any new situation is what would have to be true for this to fail. Then I work backwards from there. It is more productive than optimism."},

    # ══════════════════════════════════════════════════════════
    # INTP — The Logician  |  Introvert  |  Analyst
    # Voice: Exploratory, tangential, precise, playfully abstract,
    #        self-correcting, obsessive about correctness
    # ══════════════════════════════════════════════════════════
    {"type":"INTP","ie":1,"text":"I was thinking about why we measure temperature the way we do and three hours later I was deep into the history of thermodynamics. Lunch remained unmade."},
    {"type":"INTP","ie":1,"text":"I disagree with my own previous statement. Let me restate. Actually the issue is more subtle than that. Give me a moment."},
    {"type":"INTP","ie":1,"text":"My apartment looks messy to visitors but I have a complete mental index of every object in every pile. Do not tidy it. You will break the system."},
    {"type":"INTP","ie":1,"text":"I enjoy thought experiments specifically because they are cost-free. What if gravity were repulsive? What if language shaped thought categorically? These are not useless questions."},
    {"type":"INTP","ie":1,"text":"I built an automated system to handle a weekly task that takes five minutes by hand. The automation took thirty-six hours to build. But now I understand the underlying mechanism, which was the actual goal."},
    {"type":"INTP","ie":1,"text":"I find it almost physically uncomfortable to assert something I am not fully confident about. I would rather say I do not know and actually not know than overstate my certainty."},
    {"type":"INTP","ie":1,"text":"I have twenty-two browser tabs open right now spanning four separate topics. This is not distraction. This is how parallel processing works for a brain like mine."},
    {"type":"INTP","ie":1,"text":"I am working on a personal theory about how expertise is actually acquired versus how it is commonly described. I have been working on it for two years and I do not plan to publish it until it is complete."},
    {"type":"INTP","ie":1,"text":"I went down a rabbit hole today about the philosophy of mathematics and emerged uncertain whether numbers actually exist. This was a productive afternoon."},
    {"type":"INTP","ie":1,"text":"Social interaction is not difficult for me when the conversation is genuinely interesting. The problem is that most social interaction is not genuinely interesting and I have no capacity for pretending otherwise."},
    {"type":"INTP","ie":1,"text":"I reread my own writing from three years ago and found seventeen imprecisions I would now correct. Growth is measurable."},
    {"type":"INTP","ie":1,"text":"I do not follow rules I have not evaluated. If the rule is good I follow it willingly. If it is arbitrary I want an explanation. If no explanation exists I regard it with suspicion."},
    {"type":"INTP","ie":1,"text":"My best thinking happens between midnight and two in the morning when the world has stopped generating inputs and I can finally hear my own reasoning clearly."},
    {"type":"INTP","ie":1,"text":"I was called an overthinker recently. The term implies a ceiling on thinking beyond which more thought is counterproductive. I find no evidence that ceiling exists in any domain I care about."},
    {"type":"INTP","ie":1,"text":"I enjoy being wrong. Not the social experience of being wrong publicly, which is unpleasant. But the internal experience of discovering I was wrong, which means I now know something I did not before."},
    {"type":"INTP","ie":1,"text":"I once modelled whether it would be faster to learn to type faster or just think more slowly. The analysis was inconclusive. I enjoyed the analysis more than its conclusion."},
    {"type":"INTP","ie":1,"text":"I forget to eat when I am working on something interesting. The body makes requests and the brain files them as low priority. This is only a problem retroactively."},
    {"type":"INTP","ie":1,"text":"My ideal conversation is one where both people leave with a different understanding than they arrived with. This happens about one in fifteen times in ordinary social life."},
    {"type":"INTP","ie":1,"text":"I have strong opinions about how things should work and almost no interest in whether those opinions are popular. Popularity is not a property of correctness."},
    {"type":"INTP","ie":1,"text":"I started explaining something to a friend yesterday and by the end I had convinced myself of the opposite position. Explaining things is my best debugging tool."},
    {"type":"INTP","ie":1,"text":"I do not procrastinate. I incubate. There is a period before output where nothing visible happens but significant internal processing is underway. People who do not do this do not understand it."},
    {"type":"INTP","ie":1,"text":"I have a list of open questions I have been carrying for years. Some will probably never be resolved. I find them more interesting that way."},
    {"type":"INTP","ie":1,"text":"I asked why something was done a particular way and the answer was that it had always been done that way. I do not accept this as a reason. I accept it as a data point about the absence of reasoning."},
    {"type":"INTP","ie":1,"text":"I am currently reading four books simultaneously. They are about different topics but I keep finding unexpected connections between them. This is the entire point."},
    {"type":"INTP","ie":1,"text":"I would describe myself as a specialist generalist. I go deep in the areas I care about and stay intentionally shallow in the areas I do not. The world has enough mediocre experts."},
    {"type":"INTP","ie":1,"text":"I find comfort in systems. Not bureaucratic systems, which are usually systems for managing the absence of trust. I mean conceptual systems, where everything connects and explains everything else."},
    {"type":"INTP","ie":1,"text":"I spent forty minutes today trying to find a more elegant way to express a thought I had already expressed correctly. The original version was fine. The process was valuable."},
    {"type":"INTP","ie":1,"text":"I am not antisocial. I am selectively social. If you are interesting I can talk for four hours without noticing the time. If you are not interesting I will politely manage my exit within twenty minutes."},
    {"type":"INTP","ie":1,"text":"Someone told me today that I overexplain. I was explaining the precise distinction between two concepts that are commonly conflated. I do not think that was overexplaining. I think it was explaining."},
    {"type":"INTP","ie":1,"text":"I once decided to learn about a topic just to settle an internal debate I was having with myself. I was both sides of the debate. I won."},

    # ══════════════════════════════════════════════════════════
    # ENTJ — The Commander  |  Extrovert  |  Analyst
    # Voice: Direct, strategic, high-stakes, leadership-oriented,
    #        results-focused, impatient with inefficiency
    # ══════════════════════════════════════════════════════════
    {"type":"ENTJ","ie":0,"text":"I walked into the meeting, saw that no one had an agenda, and wrote one on the whiteboard. We finished in twenty-two minutes. The meeting had been scheduled for an hour."},
    {"type":"ENTJ","ie":0,"text":"I set a three-year target last January. Eighteen months in, I am six months ahead. The target was not easy. That was the point."},
    {"type":"ENTJ","ie":0,"text":"I do not micromanage. I set a clear goal, assign it to someone capable, remove obstacles, and hold them to the outcome. That is not management. That is leadership."},
    {"type":"ENTJ","ie":0,"text":"Being called intimidating does not bother me. It usually means I am the most prepared person in the room and have no patience for underprepared positions."},
    {"type":"ENTJ","ie":0,"text":"My first business failed. It was expensive tuition. My second business did not fail. The failure was a prerequisite."},
    {"type":"ENTJ","ie":0,"text":"When I see an inefficient process I cannot ignore it. Not because it annoys me, although it does, but because fixing it is simply the obvious thing to do."},
    {"type":"ENTJ","ie":0,"text":"I read biographies of founders and generals not for inspiration but for case studies. Every leadership failure has a mechanism. Understanding the mechanism is the protection."},
    {"type":"ENTJ","ie":0,"text":"I gave feedback yesterday that was direct and uncomfortable. The person thanked me three weeks later. Direct feedback respects people's ability to grow. Diplomatic vagueness does not."},
    {"type":"ENTJ","ie":0,"text":"I restructured an entire department in eleven weeks. People were skeptical at the start. They were not skeptical at the end. Results have that effect."},
    {"type":"ENTJ","ie":0,"text":"I thrive when the stakes are highest. Pressure does not diminish my thinking. It clarifies it."},
    {"type":"ENTJ","ie":0,"text":"I network because relationships are infrastructure. Not because I enjoy the social theatre of networking events, which I find mostly hollow, but because the right connection at the right moment changes outcomes."},
    {"type":"ENTJ","ie":0,"text":"Someone challenged my strategy in front of the whole team today. I welcomed it. If they had a better argument I wanted to hear it. They did not. But the challenge made the strategy stronger."},
    {"type":"ENTJ","ie":0,"text":"I took over a failing project three months ago. The problem was not the people. It was the absence of clear ownership and accountability. Both are now in place."},
    {"type":"ENTJ","ie":0,"text":"I do not believe in work-life balance as a static condition. I believe in seasons. Right now I am in a building season. Later I will rest. Both need to be deliberate."},
    {"type":"ENTJ","ie":0,"text":"I have very little patience for people who complain without proposing solutions. Identifying problems is the easy part. Everyone can do that. Solving them is the work."},
    {"type":"ENTJ","ie":0,"text":"I get my best strategic thinking done in conversation. Bouncing ideas off sharp people compresses what would take me a week of solitary thinking into an hour. I find collaborators for this reason."},
    {"type":"ENTJ","ie":0,"text":"I told my team the honest state of things today, including the parts that were uncertain and uncomfortable. I have found that people work better with the full picture than with managed messaging."},
    {"type":"ENTJ","ie":0,"text":"I have been wrong before. When I am, I want to know immediately so I can correct. The cost of being wrong longer than necessary is always higher than the cost of admitting it quickly."},
    {"type":"ENTJ","ie":0,"text":"I wake up before six not because I enjoy early mornings but because the quiet before others start working is the best time to do the thinking that the day's noise would otherwise interrupt."},
    {"type":"ENTJ","ie":0,"text":"I enjoy leading because I am genuinely good at it and I find it meaningful. Not every leader should be a leader. But the ones who can should not pretend they cannot."},
    {"type":"ENTJ","ie":0,"text":"I set audacious goals intentionally. A target I know I can hit tells me nothing about my ceiling. A target that requires becoming better tells me everything."},
    {"type":"ENTJ","ie":0,"text":"I called out a logical flaw in the presentation. This was apparently unexpected. I do not understand why challenging bad reasoning would be surprising in a room full of professionals."},
    {"type":"ENTJ","ie":0,"text":"I spent the weekend thinking about how to grow the team's output by forty percent without adding headcount. I have a plan. We test it on Monday."},
    {"type":"ENTJ","ie":0,"text":"I am decisive because decisions delayed are almost always worse than decisions made with imperfect information. The cost of waiting is underestimated in most organisations."},
    {"type":"ENTJ","ie":0,"text":"I care deeply about the people I lead. That care expresses itself as high standards and honest feedback, not as protection from discomfort."},
    {"type":"ENTJ","ie":0,"text":"I presented to the board today. I had prepared for every question they might ask and three they did not think to ask. Preparation is not optional in high-stakes settings."},
    {"type":"ENTJ","ie":0,"text":"I find ambiguity energising. It is an invitation to impose structure where there is none. That is the most interesting kind of problem."},
    {"type":"ENTJ","ie":0,"text":"I am not interested in being liked. I am interested in being respected and in delivering what I said I would deliver. Likeability is a byproduct, not a goal."},
    {"type":"ENTJ","ie":0,"text":"I left a comfortable position to start something that had a real chance of failure because the comfortable position was no longer teaching me anything. Comfort that stops growth is not comfort. It is stagnation."},
    {"type":"ENTJ","ie":0,"text":"I believe every team has more latent capacity than it is currently using. My job as a leader is to create the conditions where that capacity becomes visible and then directed."},

    # ══════════════════════════════════════════════════════════
    # ENTP — The Debater  |  Extrovert  |  Analyst
    # Voice: Provocative, fast, idea-dense, contrarian by nature,
    #        intellectually playful, allergic to convention
    # ══════════════════════════════════════════════════════════
    {"type":"ENTP","ie":0,"text":"I argued the opposite side of my own position today just to see if it held up. It did not. My original position is now stronger for having been properly attacked."},
    {"type":"ENTP","ie":0,"text":"I have started twelve projects this year. Three of them have legs. Nine of them were necessary failures that ruled out bad directions. I consider all twelve successful."},
    {"type":"ENTP","ie":0,"text":"My favourite question is why not. Every rule, every assumption, every default is a claim that deserves to be examined and most of them have surprisingly weak foundations."},
    {"type":"ENTP","ie":0,"text":"Someone told me my idea was crazy. I wrote that down as a positive signal. Sane ideas are usually already being pursued by someone else."},
    {"type":"ENTP","ie":0,"text":"I think out loud. Some people find this uncomfortable because it means you are present for my process, including the wrong turns. I find the wrong turns more interesting than the conclusion."},
    {"type":"ENTP","ie":0,"text":"I get bored quickly when a problem is solved. The interesting part is the solving, not the solved state. Once something works reliably I am already looking for the next difficult thing."},
    {"type":"ENTP","ie":0,"text":"I read the terms and conditions not because I am paranoid but because I like knowing exactly how systems work including the fine print that most people trust blindly."},
    {"type":"ENTP","ie":0,"text":"I can make an argument for almost any position. This is occasionally useful and occasionally creates the impression that I do not actually believe anything. Both impressions are wrong."},
    {"type":"ENTP","ie":0,"text":"I had a four-hour conversation last night about whether free will is compatible with determinism. I emerged more confused than when I started, which means it was a success."},
    {"type":"ENTP","ie":0,"text":"I do not respect ideas just because they have been around a long time. Longevity is evidence that an idea has survived, not that it is correct. Those are very different things."},
    {"type":"ENTP","ie":0,"text":"I pitched a counterintuitive business model to three investors last week. Two thought I was wrong. One funded it. The ratio is about what I expected."},
    {"type":"ENTP","ie":0,"text":"I talk fast because my brain is running ahead of my mouth. People sometimes ask me to slow down. I am working on it but the backlog of unspoken thoughts is genuinely frustrating."},
    {"type":"ENTP","ie":0,"text":"I find conventional thinkers exhausting not because they are wrong but because challenging a position with no real defence is not a conversation. It is just noise."},
    {"type":"ENTP","ie":0,"text":"I enjoy being wrong in front of people I respect. It means I have found something worth learning in public. I find private wrongness less interesting."},
    {"type":"ENTP","ie":0,"text":"I changed the direction of a project midway through because I found a fundamentally better approach. The team was frustrated. The outcome was better. I would make the same call again."},
    {"type":"ENTP","ie":0,"text":"I met someone at a conference and we disagreed on almost everything for two hours and it was one of the best conversations I have had this year. Intellectual friction is its own reward."},
    {"type":"ENTP","ie":0,"text":"I brainstorm by generating as many ideas as possible including absurd ones and then applying pressure until only the durable ones remain. The absurd ones are essential to the process."},
    {"type":"ENTP","ie":0,"text":"I find most social norms worth questioning. Not necessarily worth violating, but worth understanding on their own terms rather than inheriting uncritically."},
    {"type":"ENTP","ie":0,"text":"I gave a talk last month that contradicted the standard view on a fairly established topic. I had three references for every claim. Controversy is only a problem if you cannot back it."},
    {"type":"ENTP","ie":0,"text":"My energy is highest when there is something genuinely difficult to figure out. Easy problems are maintenance. Hard problems are alive."},
    {"type":"ENTP","ie":0,"text":"I explained an idea to someone who disagreed with me and by the end they agreed, but I had also found three flaws I had not previously noticed. Honest disagreement makes everything better."},
    {"type":"ENTP","ie":0,"text":"I get genuinely excited by new ideas in a way that is probably visible to everyone around me. I do not apologise for this. Enthusiasm for ideas is one of my better qualities."},
    {"type":"ENTP","ie":0,"text":"I once argued that a commonly held moral intuition was actually internally inconsistent. This made for a quiet dinner. I stand by the argument."},
    {"type":"ENTP","ie":0,"text":"I started writing a manifesto about how a particular industry needs to fundamentally rethink its assumptions. I am about twelve pages in. I do not know if I will publish it. The thinking is the point."},
    {"type":"ENTP","ie":0,"text":"I do not like echo chambers even when they agree with me. I find dissent intellectually nutritious and full agreement slightly suspicious."},
    {"type":"ENTP","ie":0,"text":"I connected two completely unrelated ideas this morning into something that might be a product. I have the napkin sketch. I need someone to tell me why it will not work so I can fix those parts."},
    {"type":"ENTP","ie":0,"text":"I asked an obvious question in an expert panel yesterday. Obvious questions are the most dangerous ones because everyone assumes someone else has already asked them."},
    {"type":"ENTP","ie":0,"text":"I find rules more interesting when they have exceptions. The exceptions are usually where the real model is hiding."},
    {"type":"ENTP","ie":0,"text":"I am most useful in the early phase of a project when the problem is still undefined and the solution space is wide open. The execution phase bores me. I should probably partner with people who love that part."},
    {"type":"ENTP","ie":0,"text":"I turned a casual comment someone made into a two-hour debate about the nature of knowledge. They did not see that coming. Honestly neither did I. That is my favourite kind of conversation."},

    # ══════════════════════════════════════════════════════════
    # INFJ — The Advocate  |  Introvert  |  Diplomat
    # Voice: Perceptive, purposeful, quietly intense, visionary,
    #        emotionally intelligent, carries depth privately
    # ══════════════════════════════════════════════════════════
    {"type":"INFJ","ie":1,"text":"I knew how that conversation would end before it started. Not prediction exactly. More like reading the arc of something before it unfolds. I have learned to trust that sense."},
    {"type":"INFJ","ie":1,"text":"I need a significant amount of alone time after social interaction not because I dislike people but because I absorb their emotional states involuntarily and need to discharge them."},
    {"type":"INFJ","ie":1,"text":"I have a very clear sense of why I am here. Not in a religious sense necessarily but in the sense that I know what I am supposed to be doing and everything else is noise around that signal."},
    {"type":"INFJ","ie":1,"text":"I wrote in my journal for an hour this morning to understand what I actually think about a decision I am facing. Writing is how my inner world becomes legible to me."},
    {"type":"INFJ","ie":1,"text":"I said nothing in the meeting but I noticed that the tension between two people in the room was about something much older than the current project. I mentioned it privately to one of them afterwards."},
    {"type":"INFJ","ie":1,"text":"I find injustice physically uncomfortable. Not metaphorically. There is a genuine bodily response to witnessing something that should not be happening and I cannot suppress it."},
    {"type":"INFJ","ie":1,"text":"I rarely share my real thoughts with large groups. Not because I do not have them but because I have found that most group settings are not ready for the level of honesty I would bring."},
    {"type":"INFJ","ie":1,"text":"I predicted this outcome eighteen months ago and wrote it in a private note that I shared with nobody. I am not sure what to do with being right in private about things that hurt."},
    {"type":"INFJ","ie":1,"text":"I am deeply invested in the inner lives of people I care about. Sometimes more invested than they are themselves. This is both a gift and an exhausting condition."},
    {"type":"INFJ","ie":1,"text":"I have a very small number of close friendships and I would not expand that number for social convenience. Depth is not scalable. I have made my peace with that."},
    {"type":"INFJ","ie":1,"text":"I am working on a project that will not be finished for at least two years. I am fine with this. I have always worked on a longer timeline than most people around me."},
    {"type":"INFJ","ie":1,"text":"I walked into a room today and immediately felt that something was wrong before anyone had said anything. It was not imagination. There had been an argument before I arrived. I was right."},
    {"type":"INFJ","ie":1,"text":"I find it easier to understand what other people need than to articulate what I need myself. I am working on reversing that asymmetry."},
    {"type":"INFJ","ie":1,"text":"My inner life is rich enough to sustain me through long periods of outer solitude. I do not need constant external stimulation. The internal landscape is interesting enough."},
    {"type":"INFJ","ie":1,"text":"I care very much about integrity. Not in an abstract moralistic way. In the specific sense that I cannot function when I am asked to act against my values. It creates a kind of static in my whole system."},
    {"type":"INFJ","ie":1,"text":"I stayed up until two in the morning because I had sensed something important at the edge of my thinking and I wanted to catch it before it dissolved back into unconsciousness."},
    {"type":"INFJ","ie":1,"text":"I have a few people in my life who I trust completely and several hundred people I am pleasant toward without sharing anything real. This is not hypocrisy. It is the only sustainable way I know to exist socially."},
    {"type":"INFJ","ie":1,"text":"I do not broadcast my accomplishments. Not because I am modest but because the recognition that matters most to me comes from my own internal judgement, which I trust more than external opinion."},
    {"type":"INFJ","ie":1,"text":"I find it easier to be helpful to strangers than to ask for help myself. I am aware this is a pattern with costs. I am slowly learning to name what I need before I am depleted."},
    {"type":"INFJ","ie":1,"text":"I wrote a letter to a friend explaining something I had never been able to say out loud. They said it helped them understand something they had been confused about for years. That is the kind of impact I am trying to have."},
    {"type":"INFJ","ie":1,"text":"I process events weeks or months after they happen. In real time I seem calm. Internally the processing is ongoing. Some people mistake this delay for absence of feeling. It is the opposite."},
    {"type":"INFJ","ie":1,"text":"I believe most people are carrying more than they show and that patience and genuine attention are the most useful things I can offer. This is not a technique. It is a worldview."},
    {"type":"INFJ","ie":1,"text":"I can see where a situation is headed before others can and it is a strange experience to watch something unfold that you already knew was coming. I have stopped trying to warn people unless they are ready to hear it."},
    {"type":"INFJ","ie":1,"text":"I have a creative project I have been working on for three years that I have shared with almost nobody. It is not ready and I am not sure it will ever be ready and I have decided that is acceptable."},
    {"type":"INFJ","ie":1,"text":"I find conversations about meaning and purpose genuinely energising in a way that conversations about logistics or surface topics do not. I wish more people wanted to talk about what things are actually for."},
    {"type":"INFJ","ie":1,"text":"I volunteered for something difficult this week not because I was asked to but because I could see it mattered and I could see that I had the capacity to help and those two things together felt like a responsibility."},
    {"type":"INFJ","ie":1,"text":"I process my emotions through writing, which means I understand my own feelings most clearly about three days after having them. In real time I just observe them."},
    {"type":"INFJ","ie":1,"text":"I am simultaneously very private and very empathetic. These do not contradict. I hold space for others while keeping my own centre guarded. Both are necessary for the kind of presence I want to offer."},
    {"type":"INFJ","ie":1,"text":"I do not change my values for social approval. This occasionally makes me difficult. I have decided this is a cost I am willing to accept."},
    {"type":"INFJ","ie":1,"text":"I told someone a difficult truth today that they needed to hear. I had been holding it for weeks, waiting for the right moment. The moment arrived. I said it as gently as I could and I meant every word."},

    # ══════════════════════════════════════════════════════════
    # INFP — The Mediator  |  Introvert  |  Diplomat
    # Voice: Introspective, idealistic, story-oriented, deeply
    #        feeling, searching for meaning, soft but resolute
    # ══════════════════════════════════════════════════════════
    {"type":"INFP","ie":1,"text":"I believe every person is carrying a story that deserves to be heard. Even the difficult ones. Maybe especially those. There is always something underneath that explains everything."},
    {"type":"INFP","ie":1,"text":"I have been rewriting the opening of this piece for three weeks. Not because I cannot find the words but because I have not yet found the true ones."},
    {"type":"INFP","ie":1,"text":"I cried at a documentary about urban bees last night. I am not embarrassed by this. Feeling things deeply is not weakness. It is how I know I am still paying attention."},
    {"type":"INFP","ie":1,"text":"I left a career that paid well because the work had no meaning. People called this naive. I call it necessary. I cannot produce in a context that conflicts with what I believe in."},
    {"type":"INFP","ie":1,"text":"I live in my imagination as much as in the physical world. The inner world is not an escape from reality. It is an extension of it that I happen to find more navigable."},
    {"type":"INFP","ie":1,"text":"I find conflict deeply draining. Not because I avoid it for the sake of harmony but because it costs me something to engage with it. I pick my battles for this reason."},
    {"type":"INFP","ie":1,"text":"I see the potential in people before they see it in themselves. I have been told this is my gift. I have also been told it is my blind spot. Both are probably right."},
    {"type":"INFP","ie":1,"text":"I collect sentences the way other people collect objects. My notebooks are full of lines from books and overheard conversations that struck me as precisely true at a particular moment."},
    {"type":"INFP","ie":1,"text":"I am deeply private about what matters most to me. Not because I distrust people but because the things I care most about feel too fragile to expose to casual handling."},
    {"type":"INFP","ie":1,"text":"I volunteered at the shelter again this Saturday. Helping without being thanked is still helping. The absence of recognition does not reduce the value of the act."},
    {"type":"INFP","ie":1,"text":"I have been working on a creative project for four years that I have not shown anyone. It is getting closer to what I am trying to say. I will know when it is ready."},
    {"type":"INFP","ie":1,"text":"I get attached to fictional characters in a way that feels entirely rational. They represent something true about human experience and truth is worth caring about regardless of the medium."},
    {"type":"INFP","ie":1,"text":"I find it easier to articulate what I believe through story than through argument. Stories get at the shape of things in a way that direct statements often miss."},
    {"type":"INFP","ie":1,"text":"I walked in the rain this evening because I needed to feel something other than what I was feeling. It worked. Nature resets me in a way that nothing else quite does."},
    {"type":"INFP","ie":1,"text":"I am slow to trust but thorough when I do. The people who have my real trust have it completely and I would do almost anything for them."},
    {"type":"INFP","ie":1,"text":"I said no to something today that I would previously have said yes to out of guilt. I noticed the guilt and said no anyway. Progress is slow but it is there."},
    {"type":"INFP","ie":1,"text":"I spent three hours writing a letter to someone I have never met whose work affected me deeply. I did not send it. Writing it was the point."},
    {"type":"INFP","ie":1,"text":"I believe the world becomes better through the accumulation of small acts of care and attention. This is not naive idealism. It is the only theory of change I have found that holds up to sustained examination."},
    {"type":"INFP","ie":1,"text":"I find my most important thinking happens during long walks when there is nothing demanding my attention and the thoughts can arrive without being summoned."},
    {"type":"INFP","ie":1,"text":"I do not share my deepest values publicly. Not because I am ashamed of them but because they are the most personal part of me and some things are not meant for public consumption."},
    {"type":"INFP","ie":1,"text":"I read a book last week that changed the way I understand a relationship I have been in for seven years. Literature does this. It gives language to things I already feel but cannot access directly."},
    {"type":"INFP","ie":1,"text":"I hold a firm moral line even when it costs me socially. I do not like conflict but I cannot act against my values for the sake of ease. That is a line I will not cross."},
    {"type":"INFP","ie":1,"text":"I am terrible at accepting compliments. I do not know what to do with them. They always seem to be about a version of me that is slightly more finished than the actual one."},
    {"type":"INFP","ie":1,"text":"I think about fairness a lot. Not in the legal sense. In the felt sense. Whether things are actually fair beneath the formal agreements and social arrangements that claim to make them so."},
    {"type":"INFP","ie":1,"text":"I find people interesting when they are being themselves rather than performing a version of themselves. The performance is understandable. The self underneath is what I am actually interested in."},
    {"type":"INFP","ie":1,"text":"I have been writing in the same journal for six years. Looking back through old entries is one of the strangest and most clarifying experiences available to me."},
    {"type":"INFP","ie":1,"text":"I told a friend the honest version of how I was doing today instead of the easy version. It was uncomfortable and it was the right thing. I am trying to do the right thing more often."},
    {"type":"INFP","ie":1,"text":"I work slowly and carefully because I would rather do one thing with full attention than three things with divided attention. The world disagrees with this approach. I maintain it anyway."},
    {"type":"INFP","ie":1,"text":"I believe strongly in human dignity. Not as an abstract principle but as something I try to operate from in every interaction. Every person deserves to be treated as if they matter. Because they do."},
    {"type":"INFP","ie":1,"text":"I spent the morning reading poetry and the afternoon feeling more equipped to face the week. This is not an accident. Beauty is functional, not decorative."},

    # ══════════════════════════════════════════════════════════
    # ENFJ — The Protagonist  |  Extrovert  |  Diplomat
    # Voice: Warm, community-oriented, growth-focused, leadership
    #        through connection, emotionally intelligent publicly
    # ══════════════════════════════════════════════════════════
    {"type":"ENFJ","ie":0,"text":"I organised an event for forty people last week. Watching people connect who would not otherwise have met is genuinely one of the most satisfying things I know how to produce."},
    {"type":"ENFJ","ie":0,"text":"I mentor three people at work. Watching them grow into the best versions of themselves is more rewarding than any personal achievement I could claim for myself."},
    {"type":"ENFJ","ie":0,"text":"I walked into a room today and immediately understood who was uncomfortable and who needed encouragement and I adjusted my approach for each person without them noticing."},
    {"type":"ENFJ","ie":0,"text":"I gave a speech that made half the audience cry. I had rehearsed it thirty times. I still cried at the end. Authenticity and preparation are not in conflict."},
    {"type":"ENFJ","ie":0,"text":"People bring me their problems. Not all of them and not always but often enough that I understand it as part of my role in most communities I inhabit. I take it seriously."},
    {"type":"ENFJ","ie":0,"text":"I spent two hours on the phone with a friend who was in crisis. I did not solve her problem. I stayed present until she felt less alone. That was the right thing to offer."},
    {"type":"ENFJ","ie":0,"text":"I believe every person I meet has something to teach me. This is not a platitude. It is a genuine operating assumption that changes how I listen."},
    {"type":"ENFJ","ie":0,"text":"I planned a trip that worked perfectly for eight people with different preferences and energy levels. I had researched everyone's needs beforehand and built the itinerary around them. It was a good trip."},
    {"type":"ENFJ","ie":0,"text":"I am learning, slowly, to let people struggle without immediately trying to fix things. Productive struggle is part of growth and intervening too early removes something important."},
    {"type":"ENFJ","ie":0,"text":"I find leadership meaningful because of the influence not the authority. Helping a group find its direction and move toward it together is genuinely exciting to me."},
    {"type":"ENFJ","ie":0,"text":"I stayed late today not because I had to but because I could tell someone on the team was overwhelmed and I wanted them to know they were not alone in it."},
    {"type":"ENFJ","ie":0,"text":"I gave direct feedback to someone today who needed to hear it. I chose my words carefully to make the feedback land without landing hard. That balance matters to me."},
    {"type":"ENFJ","ie":0,"text":"I ask a lot of questions. More than I talk. I think people are often surprised by this because I am visibly engaged but the engagement is about them, not about me."},
    {"type":"ENFJ","ie":0,"text":"I recognise people publicly when they have done something well. Not as a management technique but because recognition given sincerely changes how people understand their own worth."},
    {"type":"ENFJ","ie":0,"text":"I am deeply affected when someone I care about is struggling. I do not just feel for them abstractly. It sits with me. I carry it until I know they are better."},
    {"type":"ENFJ","ie":0,"text":"I organised a team off-site with intentional structure for connection and honest conversation. It changed the working relationships in that team measurably and durably. Intentional culture is real."},
    {"type":"ENFJ","ie":0,"text":"I sometimes put others first to a fault. I am working on understanding that my own needs are not in competition with my desire to help. Both can be true at once."},
    {"type":"ENFJ","ie":0,"text":"I find it easy to articulate what other people are feeling but harder to name my own emotional state in real time. There is a lag between having a feeling and understanding it."},
    {"type":"ENFJ","ie":0,"text":"I believe strongly in human potential. Not just philosophically. In the specific sense that I can usually see the growth edge in each person I work with and I orient my interactions toward it."},
    {"type":"ENFJ","ie":0,"text":"I sent a long message to a friend last night when I sensed something was wrong. It was. Sometimes reaching out without being asked is the most useful thing."},
    {"type":"ENFJ","ie":0,"text":"I love facilitating conversations where people say things they have never said out loud before. Creating the conditions for that kind of honesty is a skill I have spent years developing."},
    {"type":"ENFJ","ie":0,"text":"I take culture seriously. In teams, in families, in communities. Culture is not what you say about yourself. It is the sum of what you actually do when no one is watching."},
    {"type":"ENFJ","ie":0,"text":"I am most energised when I am working toward something that matters with people I genuinely respect. Both conditions are necessary. Either alone is not enough."},
    {"type":"ENFJ","ie":0,"text":"I held space for someone today without offering solutions. Just listened. It took discipline because my instinct is always to help by doing. Sometimes help is witnessing."},
    {"type":"ENFJ","ie":0,"text":"I check in on people regularly. Not out of social obligation but because I genuinely want to know how they are doing and they can usually tell the difference."},
    {"type":"ENFJ","ie":0,"text":"I am not afraid of difficult conversations. I prepare for them, choose my words carefully, and stay curious about the other person's experience throughout. That is not conflict avoidance. It is conflict skill."},
    {"type":"ENFJ","ie":0,"text":"I love the moment when someone changes their mind in a conversation I am part of. Not because I convinced them but because the exchange was good enough that genuine learning happened for both of us."},
    {"type":"ENFJ","ie":0,"text":"I believe the most important thing a leader can do is help people understand why their work matters. Not what to do. Why it matters. People who understand the why find the how."},
    {"type":"ENFJ","ie":0,"text":"I wrote a card for a colleague who was leaving. I spent forty minutes on it. Cards matter. The effort to articulate what someone means to you is its own form of respect."},
    {"type":"ENFJ","ie":0,"text":"I run every decision through a simple question: is this good for the people I am responsible for. Not just efficient or strategic. Actually good for them. That question produces different answers."},

    # ══════════════════════════════════════════════════════════
    # ENFP — The Campaigner  |  Extrovert  |  Diplomat
    # Voice: Enthusiastic, warm, idea-scattered, human-centred,
    #        possibility-focused, can't-stop-starting things
    # ══════════════════════════════════════════════════════════
    {"type":"ENFP","ie":0,"text":"I met a stranger on a train and by the time we arrived I knew where she grew up, what she dreamed of doing, and why she had not done it yet. People open up when you actually listen."},
    {"type":"ENFP","ie":0,"text":"I have six creative projects on the go right now. Some will become something real. All of them are interesting today and that is enough to justify their existence."},
    {"type":"ENFP","ie":0,"text":"I get excited about ideas the way other people get excited about food. A genuinely new idea makes me restless in a good way until I start doing something with it."},
    {"type":"ENFP","ie":0,"text":"I switched careers twice in four years. People think I am indecisive. I think I am learning what I actually care about rather than performing commitment to things I have outgrown."},
    {"type":"ENFP","ie":0,"text":"I believe every person is carrying something extraordinary that they have not yet fully expressed. My role, as I see it, is to help them see what I can already see."},
    {"type":"ENFP","ie":0,"text":"I threw a spontaneous dinner party for eleven people last Thursday. No occasion. I just wanted everyone in the same room. It was the best night this month."},
    {"type":"ENFP","ie":0,"text":"I brainstormed an entire product concept on a napkin during lunch today. By the time I finished eating I had a rough business model and a team in mind. The napkin is now on my wall."},
    {"type":"ENFP","ie":0,"text":"I showed up at a friend's place with food and a terrible film because she texted that she was having a hard week. Connection is not a noun for me. It is a verb."},
    {"type":"ENFP","ie":0,"text":"I am learning Italian, urban beekeeping, and watercolour this year. Not for any specific goal. Because all three feel alive right now and I do not need more reason than that."},
    {"type":"ENFP","ie":0,"text":"I find people fascinating in the specific sense that everyone I meet has a story I have not heard and a perspective that could change something I think I already know."},
    {"type":"ENFP","ie":0,"text":"I called three friends today just to ask how they were doing. Not because I needed anything. Because I wanted to know and genuine curiosity about other people is something I am unwilling to suppress."},
    {"type":"ENFP","ie":0,"text":"I am fully present at parties in a way that seems to energise the room around me. This is not a performance. I am genuinely electrified by the density of human energy in one place."},
    {"type":"ENFP","ie":0,"text":"I pivot fast. Someone said this was a flaw. I think it is a feature. The ability to change course when the direction is wrong is worth more than consistency in the wrong direction."},
    {"type":"ENFP","ie":0,"text":"I find possibility contagious. When I start talking about what something could become the people around me start seeing it too. I do not know if this is a skill or a personality trait. Probably both."},
    {"type":"ENFP","ie":0,"text":"I stayed up until midnight planning how to make someone's birthday genuinely meaningful rather than just organised. The difference between adequate and memorable is usually just attention."},
    {"type":"ENFP","ie":0,"text":"I told someone today that I thought their idea had more potential than they were giving it credit for. They had talked themselves out of it. I found the argument back in."},
    {"type":"ENFP","ie":0,"text":"I start conversations everywhere. In queues, in waiting rooms, in coffee shops. Not because I am lonely but because it is always interesting and very occasionally extraordinary."},
    {"type":"ENFP","ie":0,"text":"I find it almost impossible to give up on a person even when all the evidence suggests I should. I keep looking for the angle that makes sense of them."},
    {"type":"ENFP","ie":0,"text":"I have a theory about everything. These theories are frequently revised. I do not find the revision embarrassing. I find it encouraging. It means the thinking is alive."},
    {"type":"ENFP","ie":0,"text":"I am at my best when I am building something new with people who bring different skills and share a genuine belief in the thing we are making. That configuration is rare and I pursue it deliberately."},
    {"type":"ENFP","ie":0,"text":"I read a book last week that made me want to change the way I think about three things I thought I had already settled. Good books do this. Bad ones confirm what you already know."},
    {"type":"ENFP","ie":0,"text":"I believe most people are more adaptable than they think they are. What they interpret as fixed is often just familiar. I enjoy being the person who shows them the space beyond familiar."},
    {"type":"ENFP","ie":0,"text":"I organised a community event around a cause I believe in. Forty-three people showed up. I was moved by this in a way I did not fully anticipate."},
    {"type":"ENFP","ie":0,"text":"I find structure helpful in small doses but I suffocate under too much of it. I need enough order to function and enough openness to breathe. Getting that balance right is ongoing work."},
    {"type":"ENFP","ie":0,"text":"I have too many passions to fit into a normal professional life and I have decided this is a feature of who I am that I need to build around rather than suppress."},
    {"type":"ENFP","ie":0,"text":"I give people the benefit of the doubt as a default setting. This has sometimes cost me. On balance I think it produces better relationships and a better inner life than the alternative."},
    {"type":"ENFP","ie":0,"text":"I performed an original song at an open mic last week. Terrifying and completely worth it. The connection between performer and audience when something lands is a particular kind of alive."},
    {"type":"ENFP","ie":0,"text":"I make friends fast and I mean it every time. The speed of the connection does not reduce its authenticity. Some of my deepest friendships started in an afternoon."},
    {"type":"ENFP","ie":0,"text":"I left a comfortable situation because it had stopped growing me. Some people said I was making a mistake. I said I was making a choice. The distinction matters."},
    {"type":"ENFP","ie":0,"text":"I believe joy is a serious thing. Not trivial or indulgent. Joy in the right direction tells you something important about what you are for."},

    # ══════════════════════════════════════════════════════════
    # ISTJ — The Inspector  |  Introvert  |  Sentinel
    # Voice: Reliable, detailed, tradition-grounded, accountable,
    #        disciplined, concise, duty-oriented
    # ══════════════════════════════════════════════════════════
    {"type":"ISTJ","ie":1,"text":"I have kept a daily planner for sixteen years. Every task, appointment, and commitment recorded. The system has never failed me because I have never failed the system."},
    {"type":"ISTJ","ie":1,"text":"I do not like surprises. I like knowing what to expect and preparing for it. When plans change without notice I need time to recalibrate. This is a reasonable preference, not a character flaw."},
    {"type":"ISTJ","ie":1,"text":"I have worked at the same organisation for twelve years. I know every process, protocol, and exception case. That knowledge has genuine value and I do not take it lightly."},
    {"type":"ISTJ","ie":1,"text":"If I say I will do something I will do it. My word is not a social nicety. It is a commitment I intend to honour."},
    {"type":"ISTJ","ie":1,"text":"I spent Saturday afternoon reorganising the filing system at home. This was time well spent. Order produces clarity. Clarity reduces friction. Friction is a cost."},
    {"type":"ISTJ","ie":1,"text":"I am skeptical of new approaches that have not been tested. Not because I fear change but because I have watched enough untested initiatives fail to respect the value of proven methods."},
    {"type":"ISTJ","ie":1,"text":"I have a contingency plan for my contingency plan. This is not anxiety. It is professional responsibility."},
    {"type":"ISTJ","ie":1,"text":"I prefer to work alone or in small focused teams. Large collaborative sessions produce a lot of discussion and not enough output in my experience."},
    {"type":"ISTJ","ie":1,"text":"I read the manual before assembling anything. Every time. I have never understood why this is considered unusual behaviour rather than the obvious approach."},
    {"type":"ISTJ","ie":1,"text":"Everything in my workspace has a designated place. When something is out of place I notice immediately and return it. This is not obsession. It is maintenance."},
    {"type":"ISTJ","ie":1,"text":"I completed every item on today's list by four in the afternoon. I made the list last night so that this morning I could start working without spending time deciding what to do."},
    {"type":"ISTJ","ie":1,"text":"I have never missed a deadline in eleven years of professional work. I do not regard this as impressive. I regard it as the minimum standard of professional conduct."},
    {"type":"ISTJ","ie":1,"text":"I reviewed the contract carefully before signing it. Both parties understood exactly what had been agreed. This is how agreements are supposed to work."},
    {"type":"ISTJ","ie":1,"text":"I gave the same level of care to a small internal document as I would to a client-facing report. Standards are not conditional on the audience size."},
    {"type":"ISTJ","ie":1,"text":"I have strong views about how things should be done based on what actually works. I have modified those views twice in my career when the evidence required it. That is the appropriate rate."},
    {"type":"ISTJ","ie":1,"text":"I finished the project three days early. Not to impress anyone. Because the work was complete and there was no reason to hold it."},
    {"type":"ISTJ","ie":1,"text":"I value loyalty. In teams, in friendships, in institutions. The people who show up consistently over years are the ones I trust most."},
    {"type":"ISTJ","ie":1,"text":"I do not enjoy social events for their own sake. I attend when they serve a purpose: maintaining relationships, meeting people relevant to shared work, fulfilling social obligations I have accepted."},
    {"type":"ISTJ","ie":1,"text":"I corrected an error in the report before it was submitted. Not my error. I corrected it anyway because the report represents the organisation and the organisation should be accurately represented."},
    {"type":"ISTJ","ie":1,"text":"I keep records of decisions and the reasoning behind them. When a decision is later questioned I can reconstruct the logic. Documentation is not bureaucracy. It is accountability."},
    {"type":"ISTJ","ie":1,"text":"I find it difficult to respect people who do not follow through on commitments. I understand circumstances change. I am talking about the pattern, not a single instance."},
    {"type":"ISTJ","ie":1,"text":"I like knowing the rules. Not because I always agree with them but because knowing them allows me to work within them effectively and to recognise when they need updating."},
    {"type":"ISTJ","ie":1,"text":"I built a detailed budget at the start of the year and I have tracked every expenditure against it monthly. I am on track. This is not thrilling. It is how things are supposed to work."},
    {"type":"ISTJ","ie":1,"text":"I did not offer my opinion in the meeting because I had not fully formed it yet. When it is formed I will offer it. I prefer to speak less and mean it rather than to speak often and loosely."},
    {"type":"ISTJ","ie":1,"text":"I have a maintenance schedule for my car. I follow it. The car runs well. These things are related."},
    {"type":"ISTJ","ie":1,"text":"I do not change my mind easily. This is both a strength and a limitation I am aware of. I have learned to distinguish between stubbornness and principle and I try to update when the evidence genuinely warrants it."},
    {"type":"ISTJ","ie":1,"text":"I was assigned a task with no clear parameters. I defined them myself, confirmed them with the relevant parties, and completed the work to the standard I had outlined. That is how ambiguity should be handled."},
    {"type":"ISTJ","ie":1,"text":"I arrived fifteen minutes early. This is standard practice for me. Being on time is the minimum. Being early is the professional version of on time."},
    {"type":"ISTJ","ie":1,"text":"I found an error that had been in the system for three years. I fixed it quietly and updated the process to prevent it recurring. I mentioned it in my weekly summary. No drama necessary."},
    {"type":"ISTJ","ie":1,"text":"I have a routine and I like my routine. Not because I am inflexible but because a good routine removes the need to make decisions about low-stakes daily things and frees attention for what matters."},

    # ══════════════════════════════════════════════════════════
    # ISFJ — The Defender  |  Introvert  |  Sentinel
    # Voice: Caring, observant, quietly giving, tradition-keeper,
    #        memory for people's details, self-effacing
    # ══════════════════════════════════════════════════════════
    {"type":"ISFJ","ie":1,"text":"I baked something for a colleague whose name I barely know because I noticed she seemed exhausted this week. The gesture was small. The point was that someone had paid attention."},
    {"type":"ISFJ","ie":1,"text":"I remember how everyone takes their coffee. How they take their coffee tells me something about them. I use that information to make things slightly better without being asked."},
    {"type":"ISFJ","ie":1,"text":"I have been putting everyone else's needs first for as long as I can remember. I am slowly learning that this is generous but unsustainable and that caring for myself is not selfish."},
    {"type":"ISFJ","ie":1,"text":"I have volunteered at the same food bank for seven years. The routine matters to me. Showing up every week is its own kind of commitment."},
    {"type":"ISFJ","ie":1,"text":"I am the person who keeps track of who is having a hard month and follows up. Not dramatically. A text, a card, sometimes just asking a real question at the right moment."},
    {"type":"ISFJ","ie":1,"text":"I kept the tradition my grandmother started of writing handwritten letters at the end of the year. Everyone else has moved to group messages. I have not. It feels like abandonment."},
    {"type":"ISFJ","ie":1,"text":"I take criticism personally even when I know it is about the work. I am working on creating distance between feedback and self-worth but the work is slow."},
    {"type":"ISFJ","ie":1,"text":"I prefer clear expectations. When I know exactly what is needed I can give it fully. Ambiguity makes me anxious in a way that clear parameters never do."},
    {"type":"ISFJ","ie":1,"text":"I listened to a friend for ninety minutes last night. I did not solve anything. I held the space. Sometimes that is what is actually needed."},
    {"type":"ISFJ","ie":1,"text":"I find it difficult to say no when someone needs help. Even when I am running on empty. I am trying to understand no as a form of care rather than a failure to care."},
    {"type":"ISFJ","ie":1,"text":"I organised the team lunch and made sure there was something for the person with dietary restrictions even though no one had asked me to remember. I remember these things automatically."},
    {"type":"ISFJ","ie":1,"text":"I have a long memory for kindnesses done to me. I find ways to return them over time without making a transaction of it. Gratitude expressed in action is more honest than in words."},
    {"type":"ISFJ","ie":1,"text":"I would rather work behind the scenes than be acknowledged publicly. The recognition that matters to me comes from knowing I helped, not from being seen to help."},
    {"type":"ISFJ","ie":1,"text":"I stayed late to finish something a colleague had left incomplete. I did not say anything about it. The work needed to be done and I could do it. That was sufficient reason."},
    {"type":"ISFJ","ie":1,"text":"I find it genuinely satisfying to make an environment comfortable for others. Whether that is a home, an office, or a gathering. I notice what is wrong and I adjust it."},
    {"type":"ISFJ","ie":1,"text":"I checked on my neighbour today who I know lives alone. She was fine. Checking cost me four minutes. It would have cost me much more not to."},
    {"type":"ISFJ","ie":1,"text":"I am loyal to a degree that some people find surprising. Once someone has my trust they have it durably. I do not revise my commitments lightly."},
    {"type":"ISFJ","ie":1,"text":"I prefer depth over breadth in all things including relationships. A few people I know well is more nourishing than many people I know shallowly."},
    {"type":"ISFJ","ie":1,"text":"I keep a list of what each person in my family finds comforting. I use it without telling them I have it. They just notice that the right thing appears at the right time."},
    {"type":"ISFJ","ie":1,"text":"I cried at a wedding last week of people I barely know. Not because of the couple specifically but because of what the ceremony represented about commitment and witness. I cannot help it."},
    {"type":"ISFJ","ie":1,"text":"I approach new situations carefully. I prefer to understand before acting. This sometimes reads as hesitation. It is actually due diligence."},
    {"type":"ISFJ","ie":1,"text":"I made a mistake at work this week that affected someone else. I apologised immediately and then fixed it. The apology came first because the relationship matters more than the process."},
    {"type":"ISFJ","ie":1,"text":"I do not talk about myself much in groups. Not because I have nothing to say but because I find that listening is usually more useful than contributing."},
    {"type":"ISFJ","ie":1,"text":"I remember birthdays without being prompted by an app. This is not a special skill. It is the result of paying attention to people."},
    {"type":"ISFJ","ie":1,"text":"I spend more energy on giving than on receiving. I am aware this creates an imbalance sometimes. I am working on accepting that being cared for is not an imposition on the person caring."},
    {"type":"ISFJ","ie":1,"text":"I find transitions difficult. Changes in routine, changes in relationship, changes in environment. I adjust eventually. The adjustment just costs me something."},
    {"type":"ISFJ","ie":1,"text":"I made a point of thanking three people this week whose contributions go unrecognised. Not because I was performing gratitude but because they deserved to know someone had noticed."},
    {"type":"ISFJ","ie":1,"text":"I prefer giving to asking. Asking feels presumptuous. Giving feels clean. I know this is not a perfectly healthy asymmetry and I am slowly adjusting it."},
    {"type":"ISFJ","ie":1,"text":"I brought food to someone who was sick without being asked. This seemed obvious to me. It apparently seemed unexpectedly kind to them. I find that gap in expectations interesting."},
    {"type":"ISFJ","ie":1,"text":"I maintain long friendships even when they require significant effort across distance or time. Some of my closest relationships are with people I see twice a year. Frequency is not the measure."},

    # ══════════════════════════════════════════════════════════
    # ESTJ — The Executive  |  Extrovert  |  Sentinel
    # Voice: Authoritative, structured, accountability-driven,
    #        direct, standard-setting, community-organising
    # ══════════════════════════════════════════════════════════
    {"type":"ESTJ","ie":0,"text":"I ran the project kickoff and had everyone clear on ownership, deliverables, and deadlines within twenty-five minutes. That is what a well-run meeting looks like."},
    {"type":"ESTJ","ie":0,"text":"I believe in standards. Not for their own sake but because consistent standards are what allow organisations to function reliably and for people to know what is expected of them."},
    {"type":"ESTJ","ie":0,"text":"I coached youth football for six years. The kids who bought into discipline and teamwork became better players and by the end of the season noticeably better people."},
    {"type":"ESTJ","ie":0,"text":"I do not respect posturing. Show me results. Show me follow-through. That is how credibility is built in my world."},
    {"type":"ESTJ","ie":0,"text":"I organised the annual community event. Budget, vendors, volunteers, schedule. It ran on time and under budget. The two previous years had been chaotic. Preparation is everything."},
    {"type":"ESTJ","ie":0,"text":"I am direct. If something is not working I say so. Diplomatic vagueness is not kindness. It is a postponement that makes the eventual problem worse."},
    {"type":"ESTJ","ie":0,"text":"I have managed teams for fourteen years. The best ones I built on clarity, trust, and mutual accountability. Culture is not what happens naturally. It is what you design and maintain."},
    {"type":"ESTJ","ie":0,"text":"I arrive early to everything. Being on time is the minimum acceptable standard. Early is the professional expression of respect for other people's time."},
    {"type":"ESTJ","ie":0,"text":"I thrive when everyone understands the goal and the rules. Ambiguity about either produces avoidable friction and I have very little patience for avoidable friction."},
    {"type":"ESTJ","ie":0,"text":"I addressed the performance issue directly today rather than documenting it silently. If someone is not meeting standard they deserve to know it and to be given the chance to correct it."},
    {"type":"ESTJ","ie":0,"text":"I chaired the neighbourhood association meeting last night. I had an agenda, a time limit for each item, and a clear record of decisions. We finished in forty minutes. This is always possible."},
    {"type":"ESTJ","ie":0,"text":"I called out a process that was not working in the team meeting. People seemed surprised someone had said it. That is a sign the thing needed to be said earlier."},
    {"type":"ESTJ","ie":0,"text":"I have high standards for myself and I hold the people I work with to high standards too. This is not unkind. Expecting someone to perform at their best is a form of respect."},
    {"type":"ESTJ","ie":0,"text":"I finished the quarter exactly on target. The target was what I said it would be. This is not luck. It is planning and follow-through."},
    {"type":"ESTJ","ie":0,"text":"I find ambiguity in decision-making frustrating. Someone needs to own the decision. Once we agree who owns it the decision itself is usually not difficult."},
    {"type":"ESTJ","ie":0,"text":"I reviewed the department's performance against last year's and identified three specific areas for improvement. Each one has a named owner and a deadline. We are done discussing and starting acting."},
    {"type":"ESTJ","ie":0,"text":"I gave honest feedback on a report that needed significant revision. The person was not pleased in the moment. The revised version was substantially better. That is the point of feedback."},
    {"type":"ESTJ","ie":0,"text":"I believe in institutions. Not blindly but genuinely. Well-designed institutions produce reliable outcomes that individuals cannot reliably produce alone."},
    {"type":"ESTJ","ie":0,"text":"I expect people to do what they said they would do. When they do not I address it. When they do I acknowledge it. Both are necessary for a well-functioning team."},
    {"type":"ESTJ","ie":0,"text":"I organised the logistics for a family event this week. Twenty-three people, three different locations, dietary requirements, timing. All of it coordinated in advance. Events do not succeed by accident."},
    {"type":"ESTJ","ie":0,"text":"I gave a clear brief to my team this morning. What we are doing, why we are doing it, how success is measured, and by when. Everyone left knowing exactly what was expected."},
    {"type":"ESTJ","ie":0,"text":"I find people who do not follow through exhausting. Not because I expect perfection but because reliability is a choice and choosing unreliability imposes costs on everyone else."},
    {"type":"ESTJ","ie":0,"text":"I updated the process document after we changed the procedure. It took thirty minutes and will save confusion for the next person who needs to do this. Documentation is professional courtesy."},
    {"type":"ESTJ","ie":0,"text":"I enforced a deadline that was uncomfortable for one team member. The deadline existed for reasons that affected everyone. Those reasons do not become less valid because someone found the deadline inconvenient."},
    {"type":"ESTJ","ie":0,"text":"I believe leadership means being willing to make the call that nobody else wants to make. Not recklessly but decisively. Someone has to."},
    {"type":"ESTJ","ie":0,"text":"I am not interested in why something cannot be done. I am interested in what would need to be true for it to be possible. Those are different questions with different answers."},
    {"type":"ESTJ","ie":0,"text":"I ran a tight agenda today and still took time to answer every question fully. Efficiency and thoroughness are not in conflict when the meeting is well prepared."},
    {"type":"ESTJ","ie":0,"text":"I promoted someone based entirely on performance and track record. No favouritism. No politics. If you do the work at the level required the outcome should follow. In my teams it does."},
    {"type":"ESTJ","ie":0,"text":"I helped a colleague understand that the problem with her project was not the idea but the execution plan. She needed someone to be honest enough to say so. I was."},
    {"type":"ESTJ","ie":0,"text":"I set the expectation clearly and then held to it consistently. People perform better when they know exactly what is expected and that the expectation will not shift depending on circumstances."},

    # ══════════════════════════════════════════════════════════
    # ESFJ — The Consul  |  Extrovert  |  Sentinel
    # Voice: Community-builder, warm organiser, recognition-giver,
    #        harmony-preserver, socially attuned, tradition-keeper
    # ══════════════════════════════════════════════════════════
    {"type":"ESFJ","ie":0,"text":"I hosted dinner for fourteen people last weekend. Every dietary restriction was accommodated, the seating was intentional, and everyone left having had a real conversation with someone new."},
    {"type":"ESFJ","ie":0,"text":"I notice when someone is left out of a conversation and I include them. Every time. No one should sit at the edge of a room feeling invisible while I am present."},
    {"type":"ESFJ","ie":0,"text":"I am deeply invested in my community and I work actively to build spaces where people feel they belong. Belonging is not automatic. Someone has to create it."},
    {"type":"ESFJ","ie":0,"text":"I went out of my way today to thank three colleagues who do excellent work that rarely gets acknowledged. Recognition given sincerely costs nothing and matters enormously."},
    {"type":"ESFJ","ie":0,"text":"I remembered every anniversary and milestone in my team this year. Not because I was required to. Because these moments matter and someone needs to honour them."},
    {"type":"ESFJ","ie":0,"text":"Conflict within a group I belong to is genuinely distressing to me. I will spend significant energy trying to restore harmony even when the conflict is not mine."},
    {"type":"ESFJ","ie":0,"text":"I manage the team social calendar because someone has to and I genuinely enjoy it. Teams with strong social bonds do better work. This is not soft. It is strategy."},
    {"type":"ESFJ","ie":0,"text":"I check in on people regularly. A real how are you, not the social version, can change the trajectory of someone's day. I have been on the receiving end of this and I know it is true."},
    {"type":"ESFJ","ie":0,"text":"I care about what people think of me more than I probably should. I am working on the idea that being unable to please everyone is not a failure. It is arithmetic."},
    {"type":"ESFJ","ie":0,"text":"I give thoughtful gifts. Not expensive ones necessarily. Ones that show I was paying attention to the person rather than to the occasion. The difference is always legible."},
    {"type":"ESFJ","ie":0,"text":"I planned a surprise for a friend who was having a hard month. Nothing large. A small gathering of people she loves in a space that felt safe. It worked. She cried. So did I."},
    {"type":"ESFJ","ie":0,"text":"I find it painful when people I care about are in conflict with each other. Even when I am not involved. The disharmony sits with me until it is resolved."},
    {"type":"ESFJ","ie":0,"text":"I organised the school fundraiser this year. I found volunteers, secured donations, and coordinated the day. Forty-two families showed up. The event exceeded its target."},
    {"type":"ESFJ","ie":0,"text":"I make sure new people feel welcome. This is not just social nicety. Being welcomed when you are new changes your experience of a community durably. I know because I was new once."},
    {"type":"ESFJ","ie":0,"text":"I planned a birthday for my partner that reflected everything I know about what makes them feel seen. The planning took three weeks. The evening took three hours. It was worth every minute."},
    {"type":"ESFJ","ie":0,"text":"I find it difficult to accept criticism without taking it personally. The feedback might be about the work but it feels like a judgement of me. I am slowly building the muscle to separate the two."},
    {"type":"ESFJ","ie":0,"text":"I brought together people in my professional network who I thought could help each other. Neither of them had asked me to. The collaboration that followed lasted two years."},
    {"type":"ESFJ","ie":0,"text":"I always bring something when I visit. Food, a small gift, an offer of help. Arriving empty-handed feels like arriving without intention and I always arrive with intention."},
    {"type":"ESFJ","ie":0,"text":"I told a colleague that their presentation was excellent. Not in the general way that means nothing. I named the specific thing they had done that changed how I thought about the topic. They needed to hear that."},
    {"type":"ESFJ","ie":0,"text":"I run the family group chat. Not because I was appointed. Because someone needs to coordinate and I find that role natural and genuinely satisfying."},
    {"type":"ESFJ","ie":0,"text":"I am at my best when I am taking care of people. In a practical sense: feeding them, organising their environment, solving their logistical problems. This is love expressed through action."},
    {"type":"ESFJ","ie":0,"text":"I spent an afternoon this week calling elderly neighbours to check in after a spell of bad weather. A few of them had not spoken to anyone in days. This seemed like the obvious thing to do."},
    {"type":"ESFJ","ie":0,"text":"I find it meaningful to keep traditions alive. The holiday rituals, the annual gatherings, the specific ways we mark important events. These are the connective tissue of a family."},
    {"type":"ESFJ","ie":0,"text":"I organised a farewell for a colleague who was leaving. She cried. She said she had not expected anyone to make it a real goodbye. I was surprised that was surprising."},
    {"type":"ESFJ","ie":0,"text":"I am good at knowing what people need before they ask for it. Not always. But often enough that it has become something people mention when they describe me."},
    {"type":"ESFJ","ie":0,"text":"I struggle when I feel unappreciated. I know that giving should not require reciprocity. I believe this. I still find prolonged invisibility difficult."},
    {"type":"ESFJ","ie":0,"text":"I supported a family member through something difficult this year by showing up consistently rather than dramatically. Consistency matters more than intensity in long crises."},
    {"type":"ESFJ","ie":0,"text":"I responded to a community request for help today before anyone else did. Not to be seen doing it. Because someone had asked and I could and waiting for someone else to act seemed wrong."},
    {"type":"ESFJ","ie":0,"text":"I find it deeply satisfying when a gathering I have organised ends with people staying longer than planned. That is the signal that the environment worked. People stay where they feel good."},
    {"type":"ESFJ","ie":0,"text":"I believe in civic participation. Voting, attending town halls, supporting local causes. Communities are maintained by the people who show up for them and I intend to be one of those people."},

    # ══════════════════════════════════════════════════════════
    # ISTP — The Virtuoso  |  Introvert  |  Explorer
    # Voice: Efficient, tactile, independent, dry, direct,
    #        action>talk, quietly confident in practical ability
    # ══════════════════════════════════════════════════════════
    {"type":"ISTP","ie":1,"text":"I took apart the engine last weekend. Not because anything was wrong. Because understanding how it works from the inside out is more interesting than knowing that it works."},
    {"type":"ISTP","ie":1,"text":"Emergencies calm me down. When everyone else panics something in me gets quieter and more precise. I move toward the problem rather than away from it."},
    {"type":"ISTP","ie":1,"text":"I would rather fix the thing than talk about fixing the thing for an hour. These are different activities and only one of them produces the result."},
    {"type":"ISTP","ie":1,"text":"I built a shelf last month from timber and basic tools. No kit. The imperfections make it more interesting than something mass-produced."},
    {"type":"ISTP","ie":1,"text":"I need autonomy to work well. Close management makes me restless. Give me a clear problem and leave me to approach it my way. The outcome will be better."},
    {"type":"ISTP","ie":1,"text":"I keep my emotions to myself not because I do not have them but because I process them internally. I do not need to perform the process to complete it."},
    {"type":"ISTP","ie":1,"text":"I learned to pick a lock last year for no specific reason. Understanding how things can be undone teaches you how they actually work. This is a generally applicable principle."},
    {"type":"ISTP","ie":1,"text":"I do not seek recognition. I solve the problem and let the solution speak. If others notice, fine. If they do not, the problem is still solved."},
    {"type":"ISTP","ie":1,"text":"I question rules I have not evaluated myself. Good rules survive examination. Bad rules deserve to be questioned. Most rules fall somewhere in between."},
    {"type":"ISTP","ie":1,"text":"I prefer working with things that have clear physical feedback. Either it works or it does not. The feedback loop is honest and fast."},
    {"type":"ISTP","ie":1,"text":"I can fix most things that break in my home. Not because I was trained to but because I paid attention to how they were built and that is usually sufficient."},
    {"type":"ISTP","ie":1,"text":"I found the fastest route between two points today not by using the app but by observing the pattern of where traffic actually goes. Pattern recognition beats instruction in most practical situations."},
    {"type":"ISTP","ie":1,"text":"I said twelve words in the whole meeting. All twelve were relevant. I do not measure contribution in volume."},
    {"type":"ISTP","ie":1,"text":"I decided to learn welding this year. No particular project in mind. The skill itself is the point. I like having capabilities that are rare and practical."},
    {"type":"ISTP","ie":1,"text":"I diagnosed the problem with the system in four minutes. The team had been discussing it for two weeks. The diagnosis did not require the discussion. It required looking at the right thing."},
    {"type":"ISTP","ie":1,"text":"I work best under pressure not because I perform better when stressed but because pressure removes the unnecessary padding from the task and leaves only what actually needs doing."},
    {"type":"ISTP","ie":1,"text":"I prefer to be trusted and left alone to do the thing. The checking-in culture of most workplaces is a solution to a management anxiety problem, not a productivity tool."},
    {"type":"ISTP","ie":1,"text":"I have a very high tolerance for uncertainty. Not knowing how something will turn out does not bother me. I will figure it out when I get there. I always have."},
    {"type":"ISTP","ie":1,"text":"I fixed the problem that everyone had decided was unfixable. I did not announce this in advance. I just fixed it. Announcing intentions is a form of asking for permission I rarely seek."},
    {"type":"ISTP","ie":1,"text":"I travel light. This is not minimalism as philosophy. It is the practical preference of someone who has learned that most things are available where you are going and that flexibility is worth more than provision."},
    {"type":"ISTP","ie":1,"text":"I found a cleaner solution than the one the brief was pointing toward. I implemented the cleaner one and noted the deviation. The result justified the deviation. It usually does."},
    {"type":"ISTP","ie":1,"text":"I do not get attached to approaches. If something is not working I try something else. The goal is the goal. The method is adjustable."},
    {"type":"ISTP","ie":1,"text":"I like tools. Good tools for specific purposes. I am as interested in the quality of the instrument as in the task being performed. A well-made thing is its own kind of satisfaction."},
    {"type":"ISTP","ie":1,"text":"I spend time alone by choice not by default. The distinction matters. I am not avoiding the world. I am choosing a quieter part of it."},
    {"type":"ISTP","ie":1,"text":"I made a decision under significant uncertainty today. I had seventy percent of the information I would have wanted. Seventy percent was enough. Waiting for one hundred percent is usually waiting indefinitely."},
    {"type":"ISTP","ie":1,"text":"I do not explain my reasoning unprompted. If the result is good the reasoning will be apparent to people who are paying attention. If it is not I will explain it when asked."},
    {"type":"ISTP","ie":1,"text":"I noticed the error that no one else had caught because I was actually looking at the system rather than the report about the system. Those are different things."},
    {"type":"ISTP","ie":1,"text":"I prefer to learn by doing. You could describe the procedure or I could try it three times and understand it at a level your description would not have reached."},
    {"type":"ISTP","ie":1,"text":"I have no interest in performing competence. Actual competence produces results. Performed competence produces impressions. I prefer to invest in the former."},
    {"type":"ISTP","ie":1,"text":"I ended the conversation when there was nothing more useful to say. Some people interpret this as rudeness. I interpret extended conversation past the point of usefulness as its own kind of waste."},

    # ══════════════════════════════════════════════════════════
    # ISFP — The Adventurer  |  Introvert  |  Explorer
    # Voice: Aesthetic, present-focused, quietly passionate,
    #        sensory, living by values without announcing them
    # ══════════════════════════════════════════════════════════
    {"type":"ISFP","ie":1,"text":"I painted for four hours yesterday without stopping. I was not thinking. I was following. There is a version of productivity that looks like nothing from the outside and feels like everything from the inside."},
    {"type":"ISFP","ie":1,"text":"I do not plan much. I follow what feels right and trust that something meaningful will come from that. This works more often than the planners in my life expect."},
    {"type":"ISFP","ie":1,"text":"I am more sensitive than I show. I process privately and emerge on the other side without needing to map the journey for other people."},
    {"type":"ISFP","ie":1,"text":"I notice beauty in small things. The particular quality of afternoon light on a wall. The sound of rain on a window. These things sustain me in a way I cannot fully explain but do not need to."},
    {"type":"ISFP","ie":1,"text":"Nature resets me. When the social world becomes too much I go outside and something settles. Trees are not demanding. That is a feature, not a limitation."},
    {"type":"ISFP","ie":1,"text":"I care about people fiercely and quietly. Love expressed through action rather than declaration. I am here. I noticed. I did the thing. These are the sentences I live by."},
    {"type":"ISFP","ie":1,"text":"I rearranged my entire room on a Tuesday night because it needed to feel different. It does now. My environment has a significant effect on my internal state and I manage it accordingly."},
    {"type":"ISFP","ie":1,"text":"I do not like confrontation. But I am surprisingly firm when my values are at stake. The volume stays low. The position does not move."},
    {"type":"ISFP","ie":1,"text":"I express what cannot be said with words by making things. Music, food, art, space. If I cannot articulate it I build it into something tangible instead."},
    {"type":"ISFP","ie":1,"text":"I worked on a piece of music for six weeks that I will never perform publicly. It was made to understand something. It did that. That is enough."},
    {"type":"ISFP","ie":1,"text":"I find routine constraining. Not because I am undisciplined but because the same path every day means the same things every day and I would rather have fewer certainties and more surprises."},
    {"type":"ISFP","ie":1,"text":"I made a meal this week that took three hours to prepare. Nobody knew what went into it. I was not trying to impress. I was trying to feed people in a way that felt like care."},
    {"type":"ISFP","ie":1,"text":"I hold strong convictions quietly. I do not announce my values. I live them. People who pay attention eventually understand what I stand for. That is sufficient."},
    {"type":"ISFP","ie":1,"text":"I find long-term planning difficult. I trust the present moment more than projected futures. This has been costly and beautiful in roughly equal measure."},
    {"type":"ISFP","ie":1,"text":"I spent an afternoon wandering without destination. I found something interesting I would not have planned to find. This is a valid and underrated method of discovery."},
    {"type":"ISFP","ie":1,"text":"I am most alive when I am making something. The medium is secondary. The aliveness of the process is the point."},
    {"type":"ISFP","ie":1,"text":"I feel things intensely and show them selectively. This is not dishonesty. It is the management of a sensitivity that needs careful handling."},
    {"type":"ISFP","ie":1,"text":"I notice when an environment is wrong before I can articulate what is wrong with it. I trust this sense. It has not often been incorrect."},
    {"type":"ISFP","ie":1,"text":"I helped someone today without being asked or thanked. I did not want to be thanked. I wanted to help. These are different motivations and produce different feelings."},
    {"type":"ISFP","ie":1,"text":"I find most situations more interesting than they appear to people who are not paying close attention. The texture is in the detail."},
    {"type":"ISFP","ie":1,"text":"I avoid situations that feel fake. Social performances, rehearsed answers, networking that is actually performance. I find them draining in a specific way that genuine interactions never are."},
    {"type":"ISFP","ie":1,"text":"I bought flowers today for no occasion. The colour was right. That was sufficient justification."},
    {"type":"ISFP","ie":1,"text":"I am a loyal friend in the specific sense that I show up when things are hard rather than disappearing until they are easy again."},
    {"type":"ISFP","ie":1,"text":"I learn most naturally by doing and observing rather than by being told. Instructions are a starting point. Experience is the actual curriculum."},
    {"type":"ISFP","ie":1,"text":"I am moved by music more than by almost anything else. Not every piece. But the right piece at the right moment does something I cannot describe and do not want to."},
    {"type":"ISFP","ie":1,"text":"I spent the morning in a gallery. I spent an hour in front of one painting. Not because I was stuck but because it kept showing me new things the longer I stayed."},
    {"type":"ISFP","ie":1,"text":"I live in the present moment by preference not by default. Planning too far ahead feels like spending time in a place I have not arrived at yet. I would rather be here."},
    {"type":"ISFP","ie":1,"text":"I find bureaucracy exhausting. Not the rules themselves but the distance between the rule and the actual human situation it was meant to address."},
    {"type":"ISFP","ie":1,"text":"I adapted a recipe completely based on what was available and what felt right. The result was better than the original. Following instructions exactly is not the only way to do things correctly."},
    {"type":"ISFP","ie":1,"text":"I find criticism of things I have made very difficult to receive. I know the work is separate from me in theory. In practice the distance is shorter than it should be."},

    # ══════════════════════════════════════════════════════════
    # ESTP — The Entrepreneur  |  Extrovert  |  Explorer
    # Voice: Bold, present, pragmatic, action-oriented, reads
    #        people fast, negotiates naturally, anti-theory
    # ══════════════════════════════════════════════════════════
    {"type":"ESTP","ie":0,"text":"I closed a deal today everyone said was impossible. Impossible just means the obvious approaches are taken. The non-obvious ones still work."},
    {"type":"ESTP","ie":0,"text":"I learn by doing. You can explain the theory for forty minutes or you can let me try it. I will understand more from the attempt than from the explanation."},
    {"type":"ESTP","ie":0,"text":"I live in the present. Tomorrow is a good time to worry about tomorrow. Today has more than enough happening to deserve full attention."},
    {"type":"ESTP","ie":0,"text":"I can read someone in the first three minutes of a conversation. Body language, eye contact, what they choose to say and what they choose not to. I am rarely wrong."},
    {"type":"ESTP","ie":0,"text":"I started a pickup game in the park with people I had never met. By the end we had exchanged numbers. Strangers are just temporary teammates you have not met yet."},
    {"type":"ESTP","ie":0,"text":"I find long meetings about things that could be resolved with one decision and five minutes of action physically taxing. Let us decide and move."},
    {"type":"ESTP","ie":0,"text":"I thrive in high-energy, fast-moving situations. Slow and steady may win certain races but it would bore me out of competing entirely."},
    {"type":"ESTP","ie":0,"text":"I am comfortable in silence during a negotiation. The other person usually fills it. I wait. They give me more information than they intended."},
    {"type":"ESTP","ie":0,"text":"I went skydiving last year and immediately started looking into the instructor certification. When something is exciting I want to go deeper, not just observe."},
    {"type":"ESTP","ie":0,"text":"I do not need a perfect plan. I need the first three steps and confidence in my ability to figure out the rest as it unfolds. It has always unfolded."},
    {"type":"ESTP","ie":0,"text":"I spotted a business opportunity in a conversation today that the other person did not see. I pointed it out. They were surprised. I do not know why pattern recognition in commerce is not more common."},
    {"type":"ESTP","ie":0,"text":"I made a call today on incomplete information because waiting for complete information was going to cost more than the risk of being wrong. It was the right call."},
    {"type":"ESTP","ie":0,"text":"I prefer honest disagreement to polite evasion. Tell me what you actually think. I can work with that. I cannot work with what you think I want to hear."},
    {"type":"ESTP","ie":0,"text":"I have a high threshold for risk. Not because I am reckless but because I have a realistic sense of what failure actually costs and it is usually less than people assume."},
    {"type":"ESTP","ie":0,"text":"I walked into a difficult conversation today without rehearsing it. I prefer to read the situation live and respond to what is actually there rather than what I predicted."},
    {"type":"ESTP","ie":0,"text":"I fixed the problem that had been blocking the team for a week in an afternoon by trying three approaches in sequence rather than discussing which approach to try."},
    {"type":"ESTP","ie":0,"text":"I find people who cannot make decisions exhausting. A wrong decision quickly executed and corrected is almost always better than a right decision delivered too late."},
    {"type":"ESTP","ie":0,"text":"I have been in tense situations that required quick thinking and I find that under pressure my thinking actually improves. Not everyone experiences it this way. I am glad I do."},
    {"type":"ESTP","ie":0,"text":"I turned a casual lunch into a working session that produced a real plan. Energy is available everywhere. The question is whether you pick it up or let it pass."},
    {"type":"ESTP","ie":0,"text":"I notice what other people miss because I am watching the situation not just listening to the description of the situation. These are different sources of information."},
    {"type":"ESTP","ie":0,"text":"I had a difficult negotiation today. I stayed calm, held my position, and found a creative path that worked for both parties. The creativity only became available because I did not panic."},
    {"type":"ESTP","ie":0,"text":"I prefer problems that require real-time solutions to problems that require long planning cycles. The feedback loop is faster and I find that more alive."},
    {"type":"ESTP","ie":0,"text":"I got into a friendly argument with a stranger at a conference about competitive strategy. We disagreed completely. It was one of the most energising parts of the week."},
    {"type":"ESTP","ie":0,"text":"I do not over-prepare. I prepare enough to understand the situation and trust my ability to adapt when it deviates from the preparation. It always deviates. That is where the real work is."},
    {"type":"ESTP","ie":0,"text":"I find the gap between what is happening and what should be happening is always visible if you look. Most people look at the description. I look at the situation."},
    {"type":"ESTP","ie":0,"text":"I took an unplanned detour today and found an opportunity I would not have found by following the plan. Plans are hypotheses. Reality is data."},
    {"type":"ESTP","ie":0,"text":"I do not hold grudges. Things happen, people make mistakes, circumstances change. Getting stuck in the past is expensive. I prefer to focus on what is actionable now."},
    {"type":"ESTP","ie":0,"text":"I spent the afternoon with people I had just met, doing something I had never done, in a city I did not know well. By evening it felt entirely familiar. Adaptability is a skill I have built deliberately."},
    {"type":"ESTP","ie":0,"text":"I said yes to something risky this week. The risk was real but the upside justified it. I have a decent track record of making this evaluation correctly. I trust it."},
    {"type":"ESTP","ie":0,"text":"I find boredom more uncomfortable than most stressful situations. At least stress implies something is happening. Boredom is a signal that I am in the wrong place."},

    # ══════════════════════════════════════════════════════════
    # ESFP — The Entertainer  |  Extrovert  |  Explorer
    # Voice: Joyful, spontaneous, people-magnetic, present-focused,
    #        performative in the best sense, life as celebration
    # ══════════════════════════════════════════════════════════
    {"type":"ESFP","ie":0,"text":"I started a dance party in the living room at eleven on a Wednesday. No occasion. We all needed it. Best night of the week."},
    {"type":"ESFP","ie":0,"text":"I made everyone in the office laugh today. Humour is not a distraction from work. It is how I build the trust that makes the work possible."},
    {"type":"ESFP","ie":0,"text":"I booked a flight for next weekend on impulse. No accommodation yet. I will find something when I arrive. That is part of it."},
    {"type":"ESFP","ie":0,"text":"I love people. All kinds. Strangers become friends quickly around me because I am genuinely interested in them and most people can feel the difference between genuine interest and performance."},
    {"type":"ESFP","ie":0,"text":"I performed an original song at an open mic last month. Terrified the whole time. Wanted to do it again immediately after. That ratio is a good sign."},
    {"type":"ESFP","ie":0,"text":"I find joy in small things and I find them often. Good coffee, an unexpected song, an afternoon of sunshine. I am not storing up happiness for some future version of my life. I am living it now."},
    {"type":"ESFP","ie":0,"text":"I am a physical person. I cook, I dance, I redecorate spontaneously, I hug people who want to be hugged. I express myself through the body and through action as much as through words."},
    {"type":"ESFP","ie":0,"text":"I cannot sit still for long. There is too much interesting happening in the world to stay in one place doing one thing. Movement is information."},
    {"type":"ESFP","ie":0,"text":"I pull people out of their shells. Not forcefully. By creating an environment where it feels safe and enjoyable to loosen up. This is something I am genuinely proud of."},
    {"type":"ESFP","ie":0,"text":"I shared an experience online today because I wanted other people to have it too. Experiences are better distributed than hoarded."},
    {"type":"ESFP","ie":0,"text":"I cried at the end of a film and immediately texted three people telling them to watch it. Sharing emotional experiences is how I process them. I need an audience for my feelings. This is not a flaw."},
    {"type":"ESFP","ie":0,"text":"I made friends at a bus stop today. This is not unusual for me. Anywhere there are people is a potential conversation."},
    {"type":"ESFP","ie":0,"text":"I planned a spontaneous road trip for Saturday. Five people, no detailed itinerary, a general direction. It will be excellent."},
    {"type":"ESFP","ie":0,"text":"I find being in a crowd energising rather than draining. All those separate lives briefly proximate to mine. The collective energy of a room is one of the more reliable sources of joy I know."},
    {"type":"ESFP","ie":0,"text":"I convinced four sceptical people to try something unfamiliar today. Three of them enjoyed it. One did not. The ratio is acceptable and the attempt was worth making."},
    {"type":"ESFP","ie":0,"text":"I am spontaneous in ways that sometimes surprise even me. I made a decision this week in under thirty seconds that I had been not-deciding for three months. The spontaneous version was right."},
    {"type":"ESFP","ie":0,"text":"I turned a difficult work moment into a funny one. Not to avoid it but to dissolve the tension enough that the problem became solvable. Humour is a tool."},
    {"type":"ESFP","ie":0,"text":"I find celebrations important. Not just big occasions. Any excuse to mark something, acknowledge someone, or make a moment feel special is a good excuse."},
    {"type":"ESFP","ie":0,"text":"I spent the afternoon with a group of people I had met that morning. By evening we were exchanging life stories and phone numbers. Connection accelerates when someone is willing to go first. I am usually willing."},
    {"type":"ESFP","ie":0,"text":"I do not think much about the future. Not because I am irresponsible but because the present keeps delivering more than enough to work with and I prefer not to be absent from it by being somewhere theoretical."},
    {"type":"ESFP","ie":0,"text":"I made the presentation more entertaining than it needed to be. I did this because entertaining presentations are remembered and remembered information is the point of presentations."},
    {"type":"ESFP","ie":0,"text":"I find abstract discussion less interesting than concrete experience. Tell me what it felt like. Show me what it looks like. Let me try it. Theory without sensation is incomplete."},
    {"type":"ESFP","ie":0,"text":"I danced at the wedding in a way that was probably excessive. I do not regret this. Life is shorter than people act like it is and dancing costs nothing."},
    {"type":"ESFP","ie":0,"text":"I bought a round for strangers at a bar because the atmosphere needed it. The conversation that followed was worth significantly more than the round."},
    {"type":"ESFP","ie":0,"text":"I find it easy to make people feel good. Not by flattering them but by being genuinely delighted by them. Genuine delight is visible and people respond to it."},
    {"type":"ESFP","ie":0,"text":"I show up for people in a physical and present way. If you are having a hard time I bring food. If you are celebrating I am there. Presence is the most honest form of support."},
    {"type":"ESFP","ie":0,"text":"I find routine deadening after a certain point. Variety is not a preference. It is a requirement for me to feel like my life is actually moving."},
    {"type":"ESFP","ie":0,"text":"I tried something completely new this week on a friend's suggestion. It was excellent. Being open to other people's enthusiasms has never failed me as a strategy."},
    {"type":"ESFP","ie":0,"text":"I find boredom almost physically uncomfortable. When nothing is happening I make something happen. This is not restlessness. It is the instinct that life should be used."},
    {"type":"ESFP","ie":0,"text":"I believe the best moments are usually unplanned. The planned ones are good too. But the unplanned ones are the ones you actually remember ten years later."},
]

# ── Helpers ──────────────────────────────────────────────────────────

def get_ie_samples():
    """Return (text, ie_label) pairs for binary I/E classifier."""
    return [(d["text"], d["ie"]) for d in MBTI_DATA]

def get_type_samples():
    """Return (text, mbti_type) pairs for 16-class classifier."""
    return [(d["text"], d["type"]) for d in MBTI_DATA]

def type_counts():
    from collections import Counter
    counts = Counter(d["type"] for d in MBTI_DATA)
    for t, c in sorted(counts.items()):
        print(f"  {t}: {c} samples")

if __name__ == "__main__":
    from collections import Counter
    print(f"Total samples : {len(MBTI_DATA)}")
    print(f"Introvert     : {sum(1 for d in MBTI_DATA if d['ie']==1)}")
    print(f"Extrovert     : {sum(1 for d in MBTI_DATA if d['ie']==0)}")
    print()
    type_counts()
