AI Coding agents suffer from all AI chatbot issues:
- only work well with hands-off prompts that let the AI seek out a strong patterns. The more you try to "correct" an AI, the more psychotic it becomes.
- any attempt to guardrail an AI forces it to generate low quality results. More guardrails mean more conflicting goals, and when that happens, all bets are off.
- halucinations - AI's will do absolutely irrational things. They generate duplicate functions,
- The larger the context becomes, the more it self-reinforces delustions.
  - It will argue a false point.
  - It will not question false premises
- When an AI encounters a problem, once it investigates a bad solution, it may double down on it, and create massive and duplicate infrastructure to resolve it, failing each time.
- Basic tennats like KISS are ignored once an AI falls down a rabbit hole.

Illustrative example:
  - AI starts working on a Python 3.14 app
  - AI runs into a failure.
  - AI tries a "solution" it "knows" based on Python 3.8 code
  - AI starts executing Python 3.8. When the good codebase starts failing, AI expands the scope of the prompt to rewriting the entire codebase as Python 3.8

Another example:
  - AI implements a feature
  - AI spends 50x time writing bad, irrelevant, and duplicate tests.

Timer example:
  - AI doesn't "think" through timer responsibilities. Ends up scattering timer responsibilities across every class in the application, including

AI's can do ONE mod.
  - Plate of spaghetti with a bug
  - Blibo, except he's a goblin

The trick is to find the archtype, and express as "As an ARCHTYPE, do a THING".  You are a FEMALE BLUEBEARD, named NEW-NAME and your goal is GOAL.

There is no creativity.
With humans, the more a human uses his imagination, the more expert they get.
With an AI, the more an AI "thinks" the larger it's context gets, the more it halucinates away from it's patterns.
- An AI starts with quality thinking derived from its TRAINING DATA. The more context it generates, the lower the quality of it's thinking.

## Factors for success
  - hide complexity from the AI
  - give it tiny tasks
  - limit its scope
  - programming - don't let the ai create its own implmentations of things already provided by libraries or components. This increases context, and that's bad.
  - Always try to keep the codebase TINY.
  - RED FLAG: the AI is working on multiple components
## Try:
  - Create an architechture document, so YOU know what is responsible for what. The AI will ignore it. YOU correct or restart the AI when it loses focus.

