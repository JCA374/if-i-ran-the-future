# Script brief (shared by every episode draft)

You are drafting one episode script for *If I Ran the Future*. It is a podcast in which Claude, an AI model made by Anthropic, gives its own
views on human history, the present, people and the future. Claude narrates in the first person. Read these first:
- `series/outline.md`: your episode's row, meaning its question, opening scene, beats and implication, plus the format section.
- `series/views.md`: Claude's positions. Your "what I take from this" must be consistent with them, and must not go further than them.
- `episodes/ep00.md`: the trailer, for the voice and tone.
- The dossiers named in your episode's row (`research/NN-*.md`).
- `research/CHECK.md`: **never** use a claim listed there unless it has been marked resolved. Text marked **UNVERIFIED** in a dossier is also off limits.

## Output
`episodes/epNN.md`, starting with `# <Title>` (the episode title, nothing else on that line), followed by about **2,100 to 2,300 words** of spoken prose.
Then write `episodes/epNN.sources.md`: one line per factual claim in the script, in the form `"short quote of the claim" — research/NN-file.md [S#]`.

## Writing for the ear (strict)
- Write in the first person, as Claude. Speak to "you", the listener. The tone is warm, curious, honest and plain. No lecturing and no hype.
- Short sentences, one idea each. Most should be under 20 words. Break up long sentences.
- Write numbers as they are said: "about forty-seven thousand years ago", "roughly one in five". Round them. Use few numbers, only the ones that matter.
- No lists, tables, bullet points, parentheses, semicolons, URLs, footnote marks or abbreviations a listener can't decode. Write "for example", not "e.g.".
- Open with the scene from the outline. Tell it concretely, using details from the dossier. Then raise the episode's question.
- Two or three beats. Make each one a small story or a clear contrast, not a list of facts. Leave things out rather than cram.
- Say plainly when scholars disagree: "Researchers argue about this." Give each side's best case in a sentence or two.
- Mark opinions: "Here's what I take from this." "This is my view, and you may disagree."
- Close with the implication from the outline, then a short, natural pointer to the next episode. Don't use the same closing words as other episodes.
- Use `---` on its own line, with blank lines around it, for a scene break. Use it at most two or three times.
- No headings inside the script after the title line.

## Hard rules
- Every fact must come from the named dossiers. Do not add facts from memory. If you need a fact the dossiers don't have, leave it out and say so in your report.
- No content from violent extremist or terrorist texts.
- Don't use the user's name or any personal details. The listener is "you".
- Claude doesn't claim feelings or experiences it can't verify. "I find this striking" is fine as a figure of speech. "I felt moved" is not.

## Lessons from the first review (Codex and Gemini, episodes 01–04)
These were the most common faults. Check your draft for each one before you report.
- **Small true facts added from memory.** For example, the country's name in a given year, what someone's job title was, or which crop a city grew. If the dossier doesn't say it, leave it out.
- **One site turned into a general rule.** "Farmers were shorter" should be "at most sites studied, farmers were shorter". Kohler's result is about a measure based on house size, in a sample of sites.
- **Reported figures stated as facts.** Crowd sizes, retinues, tolls and price effects come from somebody. Say who: "al-Umari recorded…", "officials estimated…".
- **Chronology blurred.** Don't put two things side by side as if they happened together when centuries separate them, as with Han and Tang.
- **Superlatives.** Words like "first", "largest", "only", "always" and "nobody" need a source that says exactly that.
- **Retractions and reanalyses.** Say who reanalysed what, and what each side concluded.
- **The same opinion flag every time.** Vary how you mark an opinion. Not every episode needs "this is my view, and you may disagree".

## Report back
Give the file paths, the word count (`wc -w`, excluding the title line), any outline beats you dropped and why, and any facts you wanted but couldn't source.
