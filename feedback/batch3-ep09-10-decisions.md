# Batch 3 review decisions: episodes 09 and 10

Reviews: Codex (`feedback/.cx-batch3.log`) and Gemini (`feedback/.gx-batch3.log`). Each line gives the point and whether it was
applied, adapted or declined. Word counts (`tail -n +2 f | wc -w`): ep09 2,268, ep10 2,293.

## Episode 09 · Work and Wealth

### Codex
1a. The payroll study's comparison group. **Adapted.** The script no longer says the fall in employment was "compared with older workers in the same jobs". It now just says the youngest workers "lost ground in employment" in the most-exposed jobs, without naming a comparison group, since Codex says the dossier's own description of that comparison is wrong for the revised paper. Dossier issue listed below.
1b. Issue-resolution productivity measured per hour. **Declined.** The dossier's own key fact ([S18]) says "issue-resolution productivity", not "per hour", so the script keeps that wording rather than adding a rate Codex infers but the dossier doesn't state.
1c. "Still mean fewer young people get hired into it" implies the two studies tracked the same jobs. **Applied.** Now "That alone doesn't tell you how many young people will be hired into it," which doesn't claim the two studies are comparable.
2. Finland and Kenya trial results overstated. **Adapted.** Kenya is now "early results", matching Codex's own suggested wording. "Began the same year" is cut. Finland stays as "employment barely changed", matching the dossier's own "no significant employment effect"; Codex's added detail about a year-one versus later split and a benefit-rule change isn't in dossier 14, so it wasn't added.
3. GDP and the poverty line. **Applied.** "Leaves out most of the informal economy" is cut, since the accounting standard includes informal production. The poverty line is now "historical estimates... suggest that in eighteen twenty, most people alive were extremely poor," with no "three dollars a day" figure, since the historical series may use a different method.
4. Trade findings local, attribution contested. **Applied.** The elephant-curve gains are now framed as going to "people around the middle of the world's income ladder", with the dossier's own span, "from the late nineteen eighties to the Great Recession". "After China joined the World Trade Organization" is cut, since the Autor–Dorn–Hanson study window includes earlier years.
5. Opinion route and Korea wording. **Applied.** The lion-coin ship count is cut; "the earliest that archaeologists can date with confidence" is cut, since the dossier gives a broader Lydia-and-Ionia chronology. "When the fighting in Korea stopped in nineteen fifty-three" replaces language that could read as a peace settlement.

### Gemini
1a. "The fastest gains went to the world's poor" misreads the elephant curve's actual peak. **Applied.** Now "the strongest gains went to people around the middle of the world's income ladder, many of them in a rising Asian middle class."
1b. "It hasn't stopped since" overstates continuity. **Applied.** Now "Over the two centuries since, the trend has been upward."
1c. Debates section in dossier 14 has no `[S#]` entries for the named economists. **Declined.** That's a sourcing gap in the dossier, not something the script can fix; flagged for the dossier owner, not added to `CHECK.md` since it isn't a wrong claim.
2–4. Contested framing, fairness, views. **No change needed;** Gemini found none.
5. "The firm ADP" uses an undecoded acronym. **Applied.** Now "an American payroll company".

## Episode 10 · The Ideas on Offer

### Codex
1. Uneven test of "what happened when it governed?" **Applied.** The script now says up front, "For some traditions, my sources hold a governing record. For others, only a programme. Where that's all I have, I'll say so, and I won't guess." Liberals now open with Rawls moved up from later in the script, alongside Nozick. The Communist Manifesto comparison is cut from the democratic-socialism paragraph.
2. South African and Tanzanian cases given equal weight. **Applied / adapted.** The section now opens "At Kliptown, the question was who counted as part of the country." Ujamaa's best case is now "Nyerere wanted Tanzanians to rely on their own work rather than on foreign aid," not the flippant line Codex quoted. The constitution's year is dropped rather than rewritten to "decades later... the final constitution", since neither 1994 nor 1996 could be reliably attributed without checking the dossier further. Dossier issue listed below.
3. Separate Confucian thought from party rule; make the common-prosperity dispute explicit. **Applied.** The script now reads "China's Communist Party draws on ideas about duty and harmony to make its own case... Confucian ideas of role and duty don't belong to one state, though," before turning to Peng-chun Chang. Common prosperity now includes "Others see the campaign's sudden blows to private firms as chiefly about tightening party control." The poverty count carries a caveat: "A count over that many decades depends on where the poverty line is drawn, so treat it as approximate."
4. Slave-trade claim and Nozick attribution. **Applied.** Now "Congress banned bringing enslaved people into the United States, and that ban took effect only in eighteen-oh-eight," which doesn't claim this ended the Atlantic trade. The Nozick line is now framed as the critics' open question ("Critics also ask how Nozick's theory would put right old wrongs"), since Codex notes Nozick's theory does state a rectification principle; the script doesn't claim he says "little about" it.
5. Migration tally and poverty roll call. **Applied.** The four-of-five-countries tally is cut; the script keeps only "Britain's Labour Party also pledged to curb irregular migration" as a dated example. The "what does the state owe the poor" question is now three answers, Nozick, Rawls and Beveridge, not nine. The Declaration's specific provisions on leaving, returning and seeking asylum were **not** added, since dossier 10 doesn't have them sourced under `[S9]`.

### Gemini
1a. "Four of the five countries" tally without naming them. **Applied, by cutting the tally** rather than naming all five, since dossier 10's source map for that count wasn't itself solid (superseded by Codex's point 5).
1b. Trump, Meloni and Fidesz get uneven governing records. **Applied.** Trump's line is now "My sources cover that platform, not his record in office, so I won't score it," matching the "programme, not a record" framing applied across the episode.
1c. Common prosperity needs the party-control reading. **Applied**, merged with Codex's point 3.
2. UDHR cited without its contested-universality debate. **Applied.** Added "The states behind the Cairo Declaration on Human Rights in Islam later argued that its focus on the individual reflects one Western tradition. Most human rights scholars answer that its core protections are endorsed across cultures."
3a–d. Liberalism collapsed into libertarianism; democratic socialism given no best case; Ujamaa's best case sounds flippant; non-Western section could mention Gandhi's *Hind Swaraj*. **Applied** for the first three, merged with Codex's points above. **Declined** for Gandhi: dossier 10 has the text, but there was no room left in the word count once the fairness fixes were made, and the outline doesn't call for it.
4. Views consistency. **No change needed.**
5. Listening: seven philosophers crowded into one paragraph; nine-item roll call at the end; "twelve years later" should be "in nineteen sixty-seven". **Applied.** Jefferson now opens the next paragraph rather than crowding the philosophers' paragraph. The roll call is down to three. "In nineteen sixty-seven" replaces the relative date.

## Advice blocks
- Codex: correct the dossiers at the same time as the scripts. **Declined.** Dossiers are out of scope for this pass; the dependent claims were cut or softened instead, and the problems found are listed below.
- Codex: refresh every affected source-map entry. **Applied.** Both `.sources.md` files were brought in line with the final scripts.
- Codex: time each script near fifteen minutes. **Declined.** Out of scope; word counts are within the target range instead.
- Gemini: run the digit, semicolon, parenthesis and `---` checks. **Applied**, see Verified below.
- Gemini: update the source maps to match every revised claim. **Applied.**

## Opinion flags
ep09: "I'll give you my lean, not a certainty", "Here is how I read the frame-breakers' story", "I should be plain about where I sit". Doesn't use either stock phrase.
ep10: "I want to be careful with it, because this is where a voice like mine could do quiet harm", "Hold this loosely. It's my best guess, not a settled conviction". Doesn't use either stock phrase.

## Dossier problems found (not edited, for the dossier owner)
- `research/14-work-markets-economy.md` [S19] Key facts: "fell roughly 19% relative to older workers in the same occupations". Codex says the revised Stanford/ADP paper actually compares young workers in more-exposed occupations with young workers in less-exposed occupations, not young against old. Appended to `research/CHECK.md`.
- `research/10-manifestos-and-ideologies.md` [S17] Key facts: "shaping the 1994 democratic constitution". Codex says South Africa's interim constitution dates from 1994 and its final constitution from 1996, so the Charter's influence on "the" constitution needs a year check. Appended to `research/CHECK.md`.
