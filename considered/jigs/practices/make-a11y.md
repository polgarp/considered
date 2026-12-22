# Make · a11y

[a11y-02] Under reduced motion, reduce rather than remove: drop movement, delays and stagger, and keep short fades and colour changes that show a change of state.
Why: a blanket zero-duration rule also removes the cue that something changed, and delays left in place make items pop in late.
Not when: the motion is decoration only; then remove it entirely.
Check: the reduced-motion rules remove transforms and delays but keep brief opacity or colour transitions; motion driven from script checks the setting too; every animated change also leaves a static cue; anything that moves by itself for more than five seconds can be paused.

[a11y-03] Use the platform's element for the job; where you can't, build its whole contract (role, name, keyboard behaviour, focus handling), and keep anything people can't see out of reach.
Why: a div with a label and a click handler looks finished and fails everyone who doesn't use a mouse; invisible elements that still take focus or clicks trap people in a page they can't see.
Not when: a purely decorative element with no behaviour.
Check: no `aria-label` on a plain div or span; hidden or faded-out elements are inert or out of the focus order; a skip link leads past repeated navigation.
