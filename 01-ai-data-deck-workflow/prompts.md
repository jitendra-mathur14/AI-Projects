# AI Data-Deck Workflow — Copy-Paste Prompts

All the prompts from the [user guide](AI-Data-Deck-Workflow-Guide.pdf), ready to copy.
To use them for your own topic, change only the topic words in Steps 2–4. Keep the Gamma design prompt (Step 5) exactly as it is.

---

## Step 1 · Google Search (visual only)

```
jobs AI will replace in next 5 years
```

---

## Step 2 · Gemini Deep Research

Go to gemini.google.com → **Tools → Deep Research** → paste → **Start research** → export with **Share & export → Export to Docs**.

```
Research which jobs are most at risk from AI in the next 5 years, globally and in India.
Find:
- Top 10 jobs expected to decline most due to AI, with % or numbers
- Top 10 jobs expected to grow because of AI
- % of companies planning workforce cuts due to AI
- India-specific estimates of jobs at risk
- Evidence on entry-level and young workers
- Where reports disagree with each other
Use only credible sources: WEF Future of Jobs Report, World Bank, PwC AI Jobs Barometer,
Anthropic, McKinsey, IMF, major Indian reports. Cite every number with source and year.
```

---

## Step 3 · NotebookLM

Go to notebooklm.google.com → new notebook → **Add source → Google Drive** (pick the Gemini doc) → paste:

```
Extract every key number from this report about jobs at risk from AI.
Put them in a table: Metric | Value | Year | Source
Then list:
1. Top 3 most surprising numbers
2. Top 5 jobs at risk and top 5 jobs growing, for bar charts
3. Any numbers where sources disagree
Use only data from the uploaded source. Do not add outside numbers.
```

---

## Step 4 · Claude

Open claude.ai → paste this prompt, then paste the NotebookLM table under it:

```
Turn this data into a 10-slide data story titled "Will AI Take Your Job in 5 Years?"
Structure: hook slide, the fear, top 5 jobs at risk (chart), top 5 jobs growing (chart),
the India picture, the surprising twist (reports disagree), who is really at risk,
what to do now, conclusion.
For each slide give: headline (max 8 words), 2-3 bullets, exact numbers, chart type.
Make it relatable for working professionals and students.

[paste NotebookLM table here]
```

---

## Step 5 · Gamma (design)

gamma.app → **Create new → Paste in text** → paste Claude's outline.
Settings: **Presentation, 16:9, 10 cards, text amount Medium, images AI-generated**.
Paste this into **Additional instructions**:

```
Create a premium, corporate data-story presentation with this exact visual style:

THEME & COLORS
- Clean white background on every slide.
- Headlines and key text: deep navy #1F3A68. Body text: dark slate #1E2A3A.
- Small section labels: teal #0E8477, uppercase, letter-spaced (e.g. "THE FEAR").
- Charts in a blue family only: navy #1F3A68, mid blue #2F5FB3, light blue #6E9BE0.
- Stat/callout cards: very light blue fill #EEF3F9, no heavy borders.

TYPOGRAPHY
- Font: Inter throughout.
- Headline is two lines: first line regular, second line bold italic for emphasis.
- Headline about 36pt; title slide and section-opener headlines up to 54pt.
- Body text 12-14pt, short sentences. Bold the key number inside each sentence.

LAYOUT (vary these across slides)
1. Split: text on the left 55%, full-height photo on the right 45%, edge to edge.
2. Stat: 3 bold stat headings (e.g. "18M Lost", "19M Created", "Net: +1M"),
   each with a one-line explanation and source below.
3. Chart: headline + one-line insight on top, horizontal bar chart in the middle,
   2-3 bold callouts below.
4. Card: 2-4 light-blue cards side by side, each with a bold title and a 1-2 line fact.
5. Closing: big quote in large bold navy text, with a simple chart beside it.

STRUCTURE PER SLIDE
- Teal uppercase section label at top.
- Two-line headline (second line italic).
- One short framing sentence.
- Supporting stats, chart or cards, each with its source in brackets.

CHARTS
- Horizontal bar charts with every bar labelled with its value and category.
- Never leave a chart empty. Every number in the outline must appear in a chart or stat.

IMAGES
- Photorealistic, modern professional scenes: offices, people with laptops and screens,
  AI/robotic hands.
- All photos color-graded cool blue/white to match the navy palette.
- No brand logos, no text inside images.

TONE
- Confident, data-first, readable for working professionals and students.
```

Fix weak slides with Gamma's AI editing, e.g.:

```
Rebuild this as a horizontal bar chart with every value labelled.
```

```
Cut this slide to 30 words and make the key number the hero.
```

---

## Step 6 · You — check before you present

AI makes mistakes with numbers. Check the 5–6 most important numbers against their original sources, and check every chart for correct labels and values. See page 4 of the guide for the full checklist.
