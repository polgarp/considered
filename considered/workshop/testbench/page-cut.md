# Page cut

A page cut is one whole page or screen of the brief above, at the length and with the amount of content it would really have. It shows what a single panel can't: how a page is organised, how full it is, and what happens to it across widths.

Write a single self-contained file, `cut.html` (inline CSS and JS; web fonts may be linked), with:
1. **The whole page,** top to bottom, with real, brief-specific content in the quantity the brief describes. Generate rows with a script if there are many, but make them believable and uneven.
2. **Its main task working:** whatever a visitor comes to do on this page can be done once, with its feedback.
3. **Every situation the brief names:** if there is more than one, add a small control outside the page's own design to switch between them.

It should work from 320px to 1440px wide. Respect reduced motion. At the top of the file, put an HTML comment listing the decisions you made and the reason for each. Build it once, check it once, then stop. If you used a design framework, end your reply with a line starting "Jigs loaded:" listing the jig files you read.
