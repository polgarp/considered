# Make · ux

[ux-05] Design the first-use state: say what will be here, and offer the one action that starts it.
Why: an empty screen on first use is where people decide whether they understand the product; "nothing here yet" leaves them to guess the first step.
Not when: the product can't be empty on first use (the content is there from the start).
Check: the first-use state names what will appear and has a single, clearly primary first action.

[ux-15] Let the person steer what the AI does: they set how far it reaches, its output arrives as an editable draft, anything costly to reverse is confirmed first, and the manual route stays one move away.
Why: automation that replaces control leaves people stuck when it is wrong, and people trust a tool they can direct and override more than one that acts for them.
Not when: low-stakes, easily undone help (a spelling fix, a sort order) can simply happen.
Check: generated content is editable before it counts; nothing irreversible happens without a confirmation; the person can do the task without the AI.

[ux-16] Show AI output only as surely as the system knows it, and where it came from: mark what is generated (in words, not only by colour or a sparkle), keep the sources one step away, show uncertainty as a grade rather than a falsely precise number, and say plainly when there is no answer.
Why: generated text looks equally confident whether it is right or invented; marking it and its basis lets people decide how far to trust it, and a precise percentage earns more trust than it deserves.
Not when: deterministic results that are not generated (a sum, a lookup).
Check: every generated item is labelled and links to what it rests on; low-confidence items look different from confident ones; an empty result says so.

[ux-17] Design the wrong answer as a main state: the fix sits next to the output, correcting costs less than living with the mistake, a correction visibly changes what comes next, and the error never blames the person.
Why: an AI feature will be wrong some of the time, so the wrong case is a normal path, not an edge; when fixing is harder than ignoring, people stop trusting or stop checking.
Not when: nothing; every AI output has a wrong case.
Check: each generated item has an in-place way to correct, dismiss or flag it; the brief's content ranges include wrong, partial and empty outputs and each is built.
