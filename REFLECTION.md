## How I Approached the Project

Before writing any code, I decided on three things: (1) the site would be **data-driven** — all content in a `data.py`, so I could update the portfolio without touching templates; (2) it would show **real work** — the RecycleOps ecosystem apps up front, the bootcamp projects further back; (3) **zero cost and zero frameworks** — pure CSS with design tokens, vanilla JS, local message storage instead of an external email service.

Then I designed the design system (colors, typography, spacing) like in Day 65: dark palette with green accent (tied to the recycling theme), Space Grotesk for titles, Inter for text, JetBrains Mono for the “developer” touches. And then I built page by page with Jinja template inheritance.

## What was hard

- The **originality**: it's easy to copy a portfolio you like, hard to design something of your own. What helped me was choosing an "identity" first (recycling green, terminal aesthetic) and making every decision based on that.
- The **responsive CSS** without a framework — especially the mobile menu and grid layouts that need to collapse nicely.
- The accessibility details (focus states, reduced motion, skip link) that aren't visible but make a difference.

## What was easy

The Flask part: routes, template inheritance, macros, form handling with POST/redirect/flash. After so many bootcamp projects, these now come naturally.

## The biggest lesson

That a portfolio is not a list of tutorials — it's a **narrative**. Putting my real projects (three apps working in a municipality) in the center, with "what I learned" next to each project, says a lot more than twenty exercises. Also: generative SVG covers showed me that you don't always need images — a little code makes for a more consistent aesthetic.

## What I would do differently

- I would write the texts **before** the CSS — the content determines the layout, not the other way around.
- I would put the project on **Git/GitHub** from the beginning with proper commits, so that the repo itself is a sample of work.
- Next steps: real screenshots of the apps instead of SVG covers, a small blog section with Markdown, and free deploy (PythonAnywhere) when I'm ready to share it.
