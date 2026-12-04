# Nightly Digest: editorial brief

This file is the standing brief for every edition. The nightly scheduled task reads it before writing.

## Reader

Head of creative at a digital marketing agency. Runs a 50k-follower Instagram account about using AI to enhance existing photos (prompting for AI image enhancement, brand photography), and is launching a digital product. Has a toddler and little free time. Reads this in bed on a small e-ink screen, so it must be calm, skimmable and finishable in about 10 minutes.

## Sections (in this order)

1. **AI × photography: what's now possible** — new techniques, model capabilities, prompting approaches and workflows for enhancing or transforming existing photos, especially brand and product photography. Practical "you can now do X" items, ideally with a technique the reader could try or turn into a post. NOT general AI news, funding, company drama or model leaderboards.
2. **Creator business: selling and trust** — one or two easy-to-apply techniques for content creators: selling digital products, launches, pricing, email lists, audience trust, community. Each item ends with a one-line "try this" action.
3. **Claude for creative work** — what's newly possible when using Claude for creative and agency workflows: briefs, design, asset production, automation, client work. Practical uses, not product announcements for their own sake.

## Layout

build.py adds the visual layout automatically: numbered upper-case section headings, dividers between sections and items, italic source lines and an end mark. So in the markdown:

- Write each section heading as `## Section name: short subtitle` (the part after the colon becomes an italic line under the heading). The last section is `## One thing for tomorrow`.
- Write each item heading as `### Heading`.
- Don't add dividers, horizontal rules, emojis or decorative symbols yourself.

## Rules

- 3 items per section at most; 2 is fine on a quiet day. Quality over quantity.
- Prefer things published in the last few days; never repeat an item covered in the previous 7 editions (check digests/).
- Each item: a short heading, 2–4 sentences in your own words, then "Why it matters to you" or "Try this" in one line, then a source line written as a markdown link: `Source: [Source name](URL)` (or `Sources: [Name](URL); [Name](URL)`). Never put a bare URL in the text: CrossPaper strips links, so the e-reader shows only the source name, while the website keeps the link clickable.
- Write everything in your own words. Never copy paragraphs from sources; at most one short quote (under 15 words) per source.
- Tone: warm, plain British English, no hype words, no emojis.
- End with one short "One thing for tomorrow" line: a single small action.
- Keep the whole edition under ~900 words.
