# Make · motion

[motion-01] Animate only what answers a person's action, and let how often they see it decide how much: what happens many times a day changes instantly, occasional actions get a short response, and only a rare moment earns the one orchestrated moment a surface may have.
Why: a response shows what changed, but the hundredth play of the same flourish is friction.
Not when: the motion is the content (a demo, a story) and the record says so.
Check: nothing repeated or triggered from the keyboard animates its arrival; scroll reveals fire once, on persuade surfaces only.

[motion-02] Animate transform and opacity (and filter or clip-path where they stay smooth); don't animate width, height, top, left, margin, padding or box-shadow, and list the properties rather than `transition: all`.
Why: layout properties make the browser recalculate the page on every frame, which stutters on ordinary phones.
Not when: a size change is the point and is small and local; then measure it and use a transform-based technique if it stutters. For a shadow, fade the opacity of a pre-drawn shadow layer.
Check: no transitions or keyframes on layout properties or box-shadow; no `transition: all`.

[motion-03] Let duration follow distance and consequence: about 100–150 ms to acknowledge an action, 150–300 ms for a routine state change, 300–500 ms for an overlay or layout change, 500–800 ms only for the one authored moment. A group entrance is done in about 300 ms. Exits run faster than entrances, and all at once.
Why: slower feedback feels like lag; a duration that matches how far and how much things change makes cause and result readable.
Not when: the motion explains a larger change of place (a sheet arriving, a page turning) that needs its own timing.
Check: acknowledgements (hover, press) are 150 ms or less and routine state changes 300 ms or less; no exit is slower than its entrance.

[motion-10] Let motion tell the truth about structure: menus and popovers grow from their trigger, things leave the way they came, moving forward and back go in opposite directions, things that move together belong together, and what slides over sits above.
Why: when origin and direction match the cause, people read what happened without thinking; a menu that swells from its own centre has come from nowhere.
Not when: centred dialogs and sheets, which belong to the page rather than to a trigger.
Check: anchored overlays set `transform-origin` towards their trigger.

[motion-09] Give the one authored moment an idea: take it from the product's own objects (what the subject does when it is used), place it at the end of the main task, stage it by importance (what stays leads, the rest follows or simply goes), and let it end in the real, usable state.
Why: a borrowed flourish (a button that morphs into a tick) is the category default and stops delighting once everyone has it; a moment drawn from the product says something only it could say, and ending in the usable state means it never stands between the person and the next step.
Not when: operate surfaces and frequent actions (motion-01); there the moment is a quiet confirmation.
Check: the record names the idea and its source; the moment stays within motion-03's durations for an authored moment and ends with the interface ready to use.

[motion-11] Motion the person drives follows their input and can be reversed at any point: anything that can be triggered again uses a transition between two states, the state changes on the click rather than when the animation ends, and a closing overlay stops catching clicks at once.
Why: keyframes restart and jump when someone clicks twice; making people wait for an animation is the product being slow.
Not when: a one-off payoff after the person has committed (a confirmation, a first visit) may run once as keyframes.
Check: toggles, menus and dialogs animate with transitions; a closing overlay gets `pointer-events: none`.
