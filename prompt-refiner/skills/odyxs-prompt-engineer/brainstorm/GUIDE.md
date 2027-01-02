<!-- Adapted and shortened from the brainstorming skill of obra/superpowers, MIT License, Copyright (c) 2025 Jesse Vincent. See NOTICE.md. -->

> Guide of `odyxs-prompt-engineer`. This file is not a skill and does not trigger on its own.
>
> **Open when** the user wants something new or vague built, and the request does not already say what to make.
>
> **Skip when** the user already asked for a defined task, asked for `/refine`, or asked for a prompt an app sends to a model.
>
> **If they skip** the questions, state the choices you are making, then do the work.

# Brainstorm

Find out what the author wants, and why, before anything gets built.

## Start
- Everything that matters is already in the request: do it and say what you did. No questions.
- Otherwise the first message is two things: one line saying they can skip the questions and have you start, then one open question about a real moment or a concrete picture.
- If they skip: state the big choices you are making (platform, language, medium) in one line, then work.

## Conversation
- One question per message, in their words, no jargon, no list of example answers hanging off it. Offer options only when they are stuck.
- Ground to cover, never read out as a list: what makes it special, why now, what success looks like, non-goals, what would make it a failure, what exists already, what they loved or hated elsewhere.
- Find out which choices about tools and materials they want to make and which they leave to you. A choice you make is recorded as yours.
- Think of several approaches privately, drop the weak ones, show 2 or 3 only when comparing helps them decide.
- When something is easier to see than read (a screen, a layout, a flow), offer a mockup. A quick throwaway build is fine if they agree; it stays throwaway.

## Play it back
Describe each part you understand in about 200 words, mark guesses as guesses, and ask what is wrong or missing.

## Size and gate
| Size | Description lives in | Then |
|---|---|---|
| Quick clear task | the request | do it |
| Small change | the chat | build it the normal way |
| Project | a design document (intent, goals, non-goals, constraints, decisions, what is left open) | plan, then build |

Several independent projects: say so, agree an order, take one at a time.

**Nothing gets built until they approve the description.** Reading and exploring are fine. Approval covers only what you showed them.
