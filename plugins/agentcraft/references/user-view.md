# The user's view

Read this when a person will use, read or talk to what you design: an agent, a screen, a message. Start in the user's place, then make the four choices in order, before the technical structure.

## First: stand where the user stands

Follow one real case from their side, through the system as it is now: what they wanted, what they typed or clicked, what came back, what they made of it, what they did next. Say what you saw (conversations, logs, watching someone) and what you only infer from the code.

**Is the request a feeling** ("confusing", "nobody uses it", "it does not help")? Then you do not know the problem yet:
- Name the explanations that fit, each from the user's seat: "I asked for a shorter version and it had forgotten my text."
- For each: what you would see if it is true, and the cheapest way to find out.
- The proposal is finding out, plus the repairs that are right whatever comes out. Give the direction of a new design in a line at most, and say what would change it. Leave the four choices until the cause is known.

**Is the problem known?** Go on.

## 1. One promise

Write one sentence: "When <moment in their work>, <who> gets <result>, so they can <next step>."

- The next step matters most. It decides what the answer must hold and when the agent is finished.
- Test every function against the sentence. What does not serve it goes out, or is a product of its own.
- Needs "and also"? Then it is two promises. Find the one above them that a user would recognise, or go to step 4.

## 2. A few concepts that hold together

List the things a user must understand to work with it: a draft, a source, a request. For each: its name, its one purpose, and what you can do with it.

- One concept, one purpose. Two purposes in one concept surprises people: split it. Two concepts for one purpose makes them choose without a reason: merge them.
- One word per concept, the user's own word, the same in buttons, answers, errors and help.
- The same kind of request gets the same form of answer and the same kind of next step.
- Topics, flows, tools, prompts and sub-agents are your concepts, not theirs. They never show.
- More than about five concepts needs a reason. Take one away before you explain one more.

Check: let a few users explain the agent to a colleague after first use, and predict what it does with three requests. Where they are wrong, change the concept, not the manual.

## 3. Enough, and no more

Start from what the user does next, not from what the system knows. Three layers:

| Layer | Holds | Shown |
|---|---|---|
| Act | the answer or result, in the form they need for the next step, and whatever would change their decision | always, first |
| Check | where it comes from, why, what else was considered | one step away, next to what it supports |
| Trace | steps, tools, ids, timings | to builders; to users only when they need it to report a problem |

- **Too much:** take each element away in thought. Does the user then decide or do anything differently? If not, it moves down a layer or goes.
- **Too little:** what do they ask next? When most people ask the same follow-up, the answer belongs in Act.
- **Never move these down,** however short the answer must be: what is missing or uncertain and matters to the decision, what failed, what was assumed or made up, what was done in their name, and what cannot be undone.
- The amount follows the stakes and the moment. A quick lookup gets a line; a decision that is hard to reverse gets its grounds in view. During work, show what the user can act on, not every step.
- Do not ask what you can look up, and do not leave a choice to the user because you could not make it. Give a good default, say what it is, and make it easy to change.

## 4. Together or apart

How the user sees it and how it is built are two decisions. Permissions, data or owner can require several parts behind the screen; the user can still have one place to go.

**Apart for the user** when one of these differs so much that one form cannot serve both:
- the promise: another moment, another result;
- the people who use it;
- the stakes: looking something up against changing something;
- the way of working: an answer in seconds against a piece of work that goes back and forth.

**Together** when:
- people go from one to the other within one task;
- they would have to know your structure to choose the right one;
- they would have to repeat or copy what the other already knows.

When both lists apply, keep one entrance and give each its own clear mode: visible which one you are in, and nothing lost on the way.

Check: give users ten real requests and ask where they would take each. Hesitation or disagreement means the split follows your structure and not theirs.

The same question inside the agent: fixed, frequent and few inputs asks for a button or form. Open, varied or unclear asks for conversation.

## Review questions

- Is the problem seen from the user's side, or guessed from the code?
- Can you say the promise in one sentence, and does every part serve it?
- Does any concept have two purposes, two names, or a name only builders know?
- Is there something in the answer nobody acts on? Is something missing that would change what they do?
- Does the user have to know how it is built to use it?
