# Make · interaction

[interaction-03] Gate hover effects on devices that hover with a fine pointer (`@media (hover: hover) and (pointer: fine)`), make anything revealed only on hover visible where there is no hover, and size touch targets for coarse pointers.
Why: on touch screens hover styles stick after a tap and hide what changed; small targets that work with a mouse fail with a thumb.
Not when: the hover state only repeats information that is visible anyway.
Check: hover rules sit inside the hover and fine-pointer query; hover-revealed controls are visible on coarse pointers; the hit area, not the visible icon, is at least 44px on coarse pointers and 24px everywhere.

[interaction-08] Answer a press the moment it lands: every pressable element has a pressed state (a slight scale-down or a deeper fill, quick in and out), and only then is the browser's tap flash turned off.
Why: feedback on release feels late, and a control that doesn't react to the finger feels dead; removing the tap flash without a pressed state leaves no feedback at all.
Not when: inline text links, which show their state with colour and underline.
Check: buttons and tappable cards have an `:active` state; `-webkit-tap-highlight-color` is cleared only where one exists; disabled controls show no pressed state.

[interaction-09] Keep things where the person left them: an element keeps its size through its states, the page keeps its scroll and position, and typed input survives leaving the screen. Within that, reserve the line an error message needs, size buttons for their widest label (a spinner included), and draw state borders in every state, transparent when off.
Why: content that jumps under the pointer causes misclicks and reads as broken, and it happens exactly when someone is acting.
Not when: the person asked for something to expand (a disclosure, "show more").
Check: an error message doesn't move the controls below it; selected and unselected borders have the same width; going back restores position and anything typed.
