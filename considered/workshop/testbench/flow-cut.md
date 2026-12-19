# Flow cut

A flow cut is one screen of the brief above across the states a real user meets, not a single composed panel. It shows what a test cut can't: empty states, feedback after an action, and an overlay.

Write a single self-contained file, `cut.html` (inline CSS and JS; web fonts may be linked), showing the brief's main screen with a small control to switch between these states:
1. **First use:** nothing there yet, and what to do first.
2. **In use:** three to five items with real, brief-specific content.
3. **Nothing found:** a search or filter that matches nothing.
4. **Something went wrong:** the content couldn't load or save.

In the "in use" state, add:
5. **The main action and its feedback:** doing the screen's main job once, and what the screen says or shows afterwards.
6. **One overlay:** a menu, popover or confirmation dialog opened from an item, which must not be clipped by its container and must be usable with the keyboard.

Respect reduced motion. At the top of the file, put an HTML comment listing the decisions you made and the reason for each. Keep the screen within 1200px wide. Build it once, check it once, then stop. If you used a design framework, end your reply with a line starting "Jigs loaded:" listing the jig files you read.
