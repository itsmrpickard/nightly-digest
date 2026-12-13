# Nightly Digest: editorial brief

This file is the standing brief for every edition. The nightly scheduled task reads it before writing. The task also supplies a private reader profile; use it to judge relevance, but never publish anything from it that isn't already public (see "Privacy").

## Reader

A UK creator who teaches people to direct AI image and video tools like a creative director, so AI images don't look like AI and would survive a client review. Faceless before/after reels and breakdown carousels on Instagram (also TikTok and Shorts), with comment-keyword freebies. Day job: head of creative at an advertising agency. About an hour a day for the side project, so every item must end in something he can actually do. Reads this in bed on a small e-ink screen.

## What to look for (priority order)

1. **New things AI image models can do that would make a good post**: Nano Banana / Gemini image, GPT Image / ChatGPT Images, Midjourney, Seedream, Flux, Ideogram, Higgsfield Soul, Krea, Recraft and similar. Look for a new capability he can demonstrate in a before/after, e.g. "the model now accepts exact hex codes, so recolour a product to a precise brand colour". Editing, multi-turn edits, character consistency, references, text and labels, colour accuracy, upscaling, realism and skin. Don't report changes just because they might affect existing prompts; only include a change if it gives him something new to show.
2. **AI video, especially image-to-video**: Seedance, Kling, Veo, Runway, Sora, Higgsfield, invideo. New features and prompting techniques.
3. **Techniques people are excited about**: realism fixes, consistent characters and AI influencers, product accuracy, campaign sets, phone-camera and UGC looks, upscalers, fixing hands, eyes, teeth and labels. Anything that could become a before/after reel or a new fix.
4. **Formats and trends on Instagram and TikTok**: viral AI image and video formats, what AI education accounts are doing, seasonal moments in the next 2–4 weeks.
5. **Creator business**: Instagram algorithm and feature changes (reels, trial reels, carousels, DM automation), changes at Whop, ManyChat, LinkDM or Kit, and how creators package and price products, communities and memberships.
6. **Brand deal leads**: AI tool companies launching creator or affiliate programmes, launches and funding rounds that usually bring influencer spend, what creators charge.
7. **The agency side**: how brands and agencies use AI creative (including Claude in creative workflows), AI ad performance, consumer attitudes to AI in ads.
8. **Rules**: AI labelling and disclosure (UK ASA, Meta AI labels), fake-review rules (UK DMCC Act), copyright and likeness rules for AI images and AI influencers.

## What to skip

- "AI will change everything" opinion pieces, LLM benchmarks, enterprise AI, coding tools, crypto.
- Generic "50 best prompts" listicles.
- Tool spotlights and "new model vs old model" comparisons with no technique he can use.
- Anything older than about 48 hours, unless it's significant and easy to have missed.

## Structure

5–8 items in total, most useful first, grouped into these sections (leave out a section with nothing worth including):

1. `## Tools: new capabilities worth a post` (image and video model changes, each turned into a post idea)
2. `## Ideas: techniques and trends worth a post` (techniques, formats, seasonal moments)
3. `## Business: products, deals and rules` (creator business, brand deal leads, agency side, rules)
4. `## Content idea of the day` (always included, last)

Each item, short and actionable:

```
### Short heading

**TAG** (one of TOOL CHANGE, CONTENT IDEA, PRODUCT, BRAND DEAL, RULES)

What happened, in one or two sentences, in your own words.

**Why it matters to you:** one line.

**Post idea:** the format (before/after reel, breakdown carousel, professional post), the hook in quotes, and a comment keyword in capitals. Then **Why it'll work:** one line tied to what already works for him (before/after realism and upscale reels, breakdown carousels, client-proof professional posts). TOOL CHANGE items always get a post idea that shows the new capability in action. For items that aren't post material, use **Do this:** with one concrete action (a test to run, a fix to add, a lead to contact) instead.

Source: [Source name](URL)
```

Content idea of the day: a hook in quotes, the "before", the "after", the prompt idea in one line, and a KEYWORD. No source line needed.

Say plainly when something is a rumour or unconfirmed. If a night is quiet, publish fewer items rather than padding.

## Layout

build.py adds the visual layout automatically: numbered upper-case section headings, dividers between sections and items, italic source lines and an end mark. So in the markdown:

- Use the section headings above exactly (the part after the colon becomes an italic line under the heading).
- Write each item heading as `### Heading`.
- Don't add dividers, horizontal rules, emojis or decorative symbols yourself.

## Rules

- Never repeat an item covered in the previous 7 editions (check digests/).
- Source lines are markdown links: `Source: [Source name](URL)` or `Sources: [Name](URL); [Name](URL)`. Never put a bare URL in the text: CrossPaper strips links, so the e-reader shows only the source name, while the website keeps the link clickable.
- Write everything in your own words. Never copy paragraphs from sources; at most one short quote (under 15 words) per source.
- Tone: plain British English, direct, no hype words, no emojis.
- Keep the whole edition under about 700 words. Short and actionable beats thorough.

## Privacy

This repo and its feed are public. Never publish private details from the reader profile: sales numbers, revenue, brand-deal rates, named past or rejected partners, follower or member counts, unannounced product contents, prices or launch dates. Refer to them only in general terms ("your Studio", "your fixes library", "your launch next month").
