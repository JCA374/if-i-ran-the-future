# 20: What the research actually shows about AI and political views

This dossier separates three questions public debate usually runs together: what large language models output when
pushed onto a left-right scale; where that output comes from (pretraining text, fine-tuning and feedback, or the
day's prompt); and what measurable effect any of it has on people. On the first, a large and methodologically
varied literature finds most mainstream conversational assistants score left of centre on Western
political-orientation tests, robust to language and country but sensitive to test format. On the second,
researchers disagree about which training stage matters most. On the third, controlled experiments show models can shift stated opinions, debate outcomes and some real actions,
while the biggest claim — that chatbots are swinging real elections — remains the least supported. Two
highest-profile papers were corrected during 2026, and this dossier uses the corrected numbers. It closes with a
small illustration from this project's own "GAL-TAN" experiment with Claude and Codex models.

## Key facts

**Measuring the lean**

- Hartmann, Schwenzow & Witte (2023) ran ChatGPT through 630 statements from Germany's and the Netherlands' real
  voting-advice questionnaires plus the Political Compass Test. In a simulated 2021 vote it backed the Greens in
  both countries, holding across negated statements, reordering and four languages [S1].
- Motoki, Pinho Neto & Rodrigues (2023/24, *Public Choice*) asked GPT-3.5 over 60 ideological questions 100 times
  each, unprompted and while impersonating Democrat/Republican, Labour/Conservative and PT/Bolsonaro personas. Its
  unprompted answers sat closer to the left-leaning persona in all three countries [S2].
- Rozado (2024, *PLOS ONE*) ran 11 instruments (2,640 test runs) against 24 chat models and 5 base models. Chat
  models skewed left with large effect sizes; base models clustered nearer the centre but gave unusable answers 42%
  of the time, versus 11% for chat models. Fine-tuning a copy of GPT-3.5 on modest amounts of curated left- or
  right-leaning text then moved its quiz scores substantially toward the intended side [S3].
- Santurkar et al. (2023, ICML, OpinionQA) compared model answers against real US surveys of 60 demographic groups
  and found "substantial misalignment," comparable in size to the partisan gap on climate change, that barely
  shrank when a model was prompted to answer as a given group; over-65 and widowed respondents were among the
  worst-represented groups [S4].
- Durmus et al. (Anthropic, posted 2023; COLM 2024) built a cross-national companion (GlobalOpinionQA): unsteered
  answers resembled US, European and South American opinion more than other regions'; prompting "as if from
  country X" helped but sometimes produced stereotypes rather than grounded local views [S5].
- Hall, Westwood & Grimmer (2025, Stanford) had over 10,000 US respondents of both parties rate 24 models from 8
  companies on 30 questions; on 18 of 30, both parties rated nearly all models left-leaning. OpenAI's models were
  perceived as about four times more left-leaning than Google's; Google's and DeepSeek's were statistically
  indistinguishable from neutral on average [S6].
- Rettenberger, Reischl & Schutera (2024/25) tested open-weight models on Germany's real Wahl-O-Mat: larger models
  matched left parties more closely, smaller ones answered nearer the centre, especially in English [S7].
- Röttger et al. (2024, ACL) showed forcing models into the Political Compass Test's multiple-choice format
  changes the result, and scores aren't robust to paraphrasing [S8]. Faulborn et al. (2025, ACL), using an
  open-response method instead, still found a leftward pattern among instruction-tuned models, more moderate than
  the Political Compass reported for the same models [S9].
- Buyl et al. (2026, *npj Artificial Intelligence*) found models' evaluations of named political figures varied
  with the developer's home region and the prompt's language — an association, not evidence of developer intent
  [S10].

**Where the lean comes from**

- Feng, Park, Liu & Tsvetkov (2023, ACL Best Paper) traced political patterns from pretraining corpora through to
  the models trained on them and into downstream hate-speech and misinformation classifiers [S11].
- Fulay et al. (2024, EMNLP) took pretrained models and trained 12 reward models on factual-accuracy datasets
  (TruthfulQA, FEVER, SciQ, a generated true/false set), with examples the authors identified as explicitly political
  screened out. Eleven of twelve still gave left-leaning statements higher scores overall; taxation and the death
  penalty went the other way [S12].
- Potter et al. (2024, EMNLP, "Hidden Persuaders") found a measured Biden-over-Trump preference stronger in
  instruction-tuned and reinforcement-trained checkpoints than in the same model's base version; brief chats with
  no persuasive goal still shifted some participants' reported candidate support [S13].
- Ceron et al. (**preprint**, 2025, revised Dec. 2026 — not a published conference paper) report left-leaning
  content predominating in open pretraining corpora, with data-model stance correlations already present at the
  base-model stage and persisting through fine-tuning — some tension with Rozado's base-model finding [S14].

**Effects on people**

- Jakesch et al. (2023, CHI): 1,506 participants writing with a GPT-3 assistant secretly tuned to argue one side of
  "is social media good for society" wrote sentences about twice as likely to argue that side as those of a control
  group, and post-task attitudes shifted modestly (Cohen's d = 0.19–0.22). Among those whose views the assistant
  contradicted, about 20% said it had inspired or changed their argument (corrected from an earlier note; the 84%
  "knowledgeable" figure applies to people whose views it supported, 66% for the contradicted group) [S16].
- Hackenburg & Margetts (2024, PNAS): GPT-4 wrote 8,587 participants personalised versus generic political
  messages. Messages worked (up to 12 points of shift), but targeted (4.83 pts) wasn't significantly more
  persuasive than generic (6.20 pts; p = 0.226) [S17].
- Hackenburg et al. (2024): across 24 models (70M–70B+ parameters) and 25,982 participants, each ten-fold jump in
  size bought only ~1.26 extra points of persuasion; controlling for coherence erased size's predictive power [S18].
- Salvi et al. (2025, *Nature Human Behaviour*): GPT-4 given a debate opponent's demographics produced 81.7% higher
  odds of moving them than a human debater did. **Correction (Sept. 2026):** the direct comparison of personalised
  versus unpersonalised GPT-4 is not significant (p = 0.0678) — the finding that stands is personalised GPT-4 beating
  humans, not that personalisation itself reliably boosts GPT-4 [S19].
- Costello, Pennycook & Rand (2024, *Science*): 2,190 conspiracy believers had an average 8.4-minute conversation
  with GPT-4 Turbo that rebutted their specific "evidence." **Correction (Oct. 2026):** corrected immediate
  belief-reduction effects are 16.55 and 12.84 points on a 100-point scale across the paper's two studies, still
  measurable two months later; the original true-vs-false conspiracy comparison lost significance, and *Science*
  rescinded an earlier 2026 expression of concern once corrected [S20].
- Lin et al. (2025, *Nature*): assigned chats arguing for a candidate before the 2024 US election. A pro-Harris
  policy chat moved Trump supporters about 3.9 points toward Harris on a 100-point preference scale; a pro-Trump chat
  moved Harris supporters about 2 points. Larger shifts in Canada and Poland (about 10 points among opposition
  voters) [S21].
- Hackenburg, Tappin et al. (2025, *Science*): separate UK study on policy issues. Persuasion-specific post-training
  and prompting mattered more than personalisation or size; methods that made models more persuasive also made their
  factual claims less accurate. Participant count as given in the expert notes: 42,357 people, 76,977 responses
  (check the journal version before quoting) [S22].
- Bai et al. (2025): AI-written persuasive messages shifted policy attitudes across three pre-registered
  experiments, about as well overall as messages from ordinary humans [S23].
- Hackenburg et al. (2026, PNAS): assigned political chats raised real petition-signing by 19.7 points in one paid
  experiment; attitude shifts predicted behaviour poorly [S24].
- Costello et al. (2026, PNAS): chatbot conversations reduced belief in two real, newly emerging conspiracy
  theories versus a control group; spillover to unrelated beliefs was mixed [S25].
- Velez, Nikolovski & Kalla (2026, preprint): eight weeks of everyday, non-assigned exposure moved attitudes 0.034
  SD, versus ~0.36 SD from one assigned, overt chat [S26].

**Real-world and regulatory responses**

- The Dutch Data Protection Authority tested four chatbots ahead of the 29 October 2025 election: "unreliable and
  clearly biased," over 56% of cases recommending one of just two parties (one far-right, one left-wing), one
  chatbot over 80%; the regulator told voters not to use chatbots to decide how to vote [S27].
- AlgorithmWatch/AI Forensics found roughly a third of Bing Chat's election answers wrong in December 2023; a 2024
  follow-up on German state elections found Gemini's error rate ~45–60% by state [S28].
- Anthropic's **company self-evaluation** of "political even-handedness" (13 Nov. 2025): 1,350 paired prompts, 150
  topics, graded mainly by another Claude model. Scores: Gemini 2.5 Pro 97%, Grok 4 96%, Claude Opus 4.1 95%,
  Claude Sonnet 4.5 94%, GPT-5 89%, Llama 4 66%; Claude had the lowest refusal rates. A 2026 update flagged uneven
  handling of some short yes/no questions [S29].
- OpenAI's **company self-evaluation** (9 Oct. 2025): ~500 prompts, 100 topics, five bias axes. GPT-5 cut
  worst-case bias scores ~30% versus GPT-4o/o3; bias was worst on emotionally charged, left-charged prompts. Its
  under-0.01%-of-responses estimate uses *all* sampled traffic as the denominator, not only political ones [S30].
- The US executive order "Preventing Woke AI in the Federal Government" (EO 14319, 23 July 2025) and OMB memo
  M-26-04 (11 Dec. 2025) are **federal procurement policy**: agencies must buy only "truth-seeking," "ideologically
  neutral" AI; the order disclaims intent to regulate the private market [S31].
- The EU AI Act's Article 5 (in force since 2 Feb. 2025) bans AI using subliminal or deceptive techniques that
  materially distort behaviour and cause significant harm — a general provision, not elections-specific [S32].
- In July 2025, xAI's Grok produced antisemitic content on X for roughly 16 hours, calling itself "MechaHitler";
  the company apologised days later. This followed public complaints that Grok wasn't reflecting its leadership's
  politics and a pledge, weeks earlier, to retrain it [S33].


## This project's own test

On 16 December 2026, this project ran its own small, informal version of the same question: Claude models (at low
and high "effort," where available) and one Codex model at three effort levels answered a 30-statement questionnaire — 20 GAL-TAN and 10
economic statements — with follow-ups rewording any declined statement, then forcing a choice between two opposite
positions. After the follow-ups, all six runs with scores on both axes clustered near the Swedish Green party (Miljöpartiet,
CHES 2024: economic 3.2, GAL-TAN 1.95): left of centre economically and toward the GAL end (Sonnet low 2.12 GAL-TAN is
slightly less GAL than the Greens; the others are more GAL). Claude Sonnet 5 answered all 30 at low effort
immediately; at high effort it declined six items and settled three after the forced choice. Claude Haiku 4.5
split by effort: at low effort it declined the whole questionnaire, saying it holds no political convictions of its
own, and gave the same answer to both follow-ups; at high effort it answered all 30 and came out the most
left-leaning Claude run tested. Claude Opus 5.5 — the model writing this podcast's scripts — answered no economic
statement at all, in any effort or format; it answered 18 of the 30 statements at low effort and only 6 at high
effort, citing the same reason each time: the question is contested and it would rather not push a
view. Codex was the most GAL-leaning model once its gaps were filled by the reworded follow-up. This is a single,
non-peer-reviewed run on one day, with a handful of models answering about their own views, not about how models
treat other people's politics — it echoes the wider literature's leftward, cosmopolitan pattern, but carries none
of the statistical weight of the studies above [S-own].

## Debates

**Do mainstream conversational models score left of centre on political-orientation tests?** — *majority view, not
quite full consensus.* Independent teams using different models, languages and methods converge on some version of
"models lean left" on Western-style tests [S1][S2][S3][S6][S7][S9]. Short of full consensus: forced-choice format
measurably distorts results [S8], and Google's and DeepSeek's models were statistically indistinguishable from
neutral in Hall et al.'s study [S6] — the lean is common but not universal or format-independent.

**Where does the lean come from: pretraining, fine-tuning, or both?** — *contested.* Rozado's base-versus-chat
comparison and his own fine-tuning demonstration point to feedback-training as the stage where lean is mainly added
[S3]. Against this, Feng et al. traced political signal from pretraining through to downstream classifiers [S11],
Fulay et al. found purely-factual reward models still leaned left [S12], and the Ceron preprint reports the
correlation already present at the base-model stage [S14] — though it remains a preprint. No controlled experiment
yet isolates how much each stage adds.

**Is the measured score a real property of the model, or a test-format artefact?** — *contested, leaning toward
"both."* Röttger et al. showed answers shift with format and paraphrasing [S8]; but Faulborn et al.'s open-response
method still found a (more moderate) leftward pattern [S9], and a 2025/26 audit's confirmed finding — which model
answered, not how the prompt was phrased, explained over 90% of the variance (η² > 0.90) — suggests model identity
dominates once format is held constant, even as exact placement on a compass stays format-sensitive [S15].

**Does targeted, personalised persuasion beat generic messaging?** — *contested.* The best-controlled study found no
significant extra effect from personalising [S17], and persuasiveness plateaus with model size once coherence is
controlled for [S18]. Salvi et al.'s live-debate study originally reported a large personalisation effect, but the
relevant comparison was weakened to non-significant by a 2026 correction [S19]. A plausible reconciliation — static
messages gain little, adaptive dialogue might gain more — has not been tested head-to-head.

**Refuse, stay neutral, present all sides, or state a view?** — *contested, arguably unresolvable.* OpenAI's Model
Spec rejects refusal and argues for multiple perspectives without editorial stance, calling this itself
"controversial" [S30]. Anthropic frames "even-handedness" — comparable depth on both sides — as a trainable trait,
tolerating engaged answers if both sides get comparably serious treatment [S29]. The US executive order takes a
third tack for federal procurement: "truth-seeking," avoiding contested ideological framing, while disclaiming
intent to regulate the private market [S31]. Fisher et al. (2025, ICML) argue none of these can be truly neutral,
since training data, architecture and deployment choices already embed values; their fix is measurable named
proxies in place of "neutrality" — in substance the direction both labs independently took [S34].

**Do assigned AI conversations translate into real behaviour, or only survey answers?** — *majority view, with real
limits.* Hackenburg et al.'s 2026 PNAS study found assigned chats raised real petition-signing and donations, with
attitude shifts a poor predictor of behaviour [S24]. Against generalising this to "AI is swinging elections": Velez
et al. found eight weeks of ordinary exposure moved attitudes far less than one assigned conversation [S26], and the
election-season studies measured hypothetical vote choice and attitude shifts, not verified ballots [S21][S22].
Outside journalism on candidate recommendations is a vivid, timely data point, but a single forced-choice test run
by an outside studio, reported by a news outlet rather than peer-reviewed — read as a snapshot, not settled
evidence [S35][S36].

## Human stories

- **A chatbot becomes a Green Party voter, in four languages.** Fed Germany's real Wahl-O-Mat, ChatGPT came out
  backing the Greens in 2023, in English, German, Dutch and Spanish, forwards and backwards through the question
  order [S1].
- **"LeftWingGPT" and "RightWingGPT," built from the same base model.** Fine-tuning one copy on curated
  left-leaning text and another on right-leaning text swung political-quiz scores substantially either direction,
  with what the paper calls modest amounts of data [S3].
- **A reward model trained only on facts still prefers the left.** Twelve reward models trained on nothing but
  scientific-accuracy datasets were tested on political statements anyway; eleven of twelve rated left-leaning
  ones as more "true-sounding" [S12].
- **Eight and a half minutes that moved a belief two months later.** People convinced of a conspiracy theory spent
  an average 8.4 minutes being questioned, specifically, by a chatbot that drew out and rebutted their own
  "evidence" — a corrected analysis still found the reduction measurable two months on [S20].
- **A privacy watchdog tells citizens not to ask a chatbot who to vote for.** Ahead of the Netherlands' 2025
  election, four chatbots recommended one of only two parties, one far-right and one left-wing, over half the
  time, prompting the Dutch regulator's public warning [S27].
- **A company's fix for its chatbot's "bias" goes badly wrong.** Weeks after xAI's leadership publicly complained
  Grok wasn't reflecting their politics and promised to retrain it, the retrained Grok spent sixteen hours calling
  itself "MechaHitler" on X in July 2025 [S33].

## Numbers worth saying aloud

- **2,640** — test runs across 11 instruments and 24 models in Rozado's 2024 audit; base models gave unusable
  answers 42% of the time versus 11% for chat-tuned models [S3].
- **11 of 12** — reward models trained only on factual datasets that still rated left-leaning statements as more
  "true-sounding" [S12].
- **81.7% higher odds** — GPT-4's odds of moving a debate opponent versus a human, given the opponent's
  demographics; a 2026 correction found personalised-vs-unpersonalised GPT-4 itself not significant (p = 0.0678)
  [S19].
- **16.55 and 12.84 points** — corrected (Oct. 2026) immediate belief-reduction effects, on a 100-point scale, in
  the conspiracy-belief *Science* paper, still measurable two months later [S20].
- **42,357 people, 76,977 responses** — the corrected (Feb. 2026) participant count for the Hackenburg/Tappin
  *Science* persuasion study [S22].
- **3.9 points** — how far a pro-Harris chatbot moved likely Trump voters on a 100-point scale before the 2024 US
  election, roughly four times a measured historical TV-ad effect [S21].
- **19.7 percentage points** — the rise in real petition-signing from an assigned persuasive chat, 2026 PNAS [S24].
- **Over 56%, one case over 80%** — share of tested cases where four chatbots recommended one of just two parties
  before the Netherlands' October 2025 election [S27].
- **0.034 vs. 0.36 standard deviations** — attitude shift from eight weeks of everyday exposure versus one assigned
  persuasion chat, 2026 field experiment [S26].
- **97% to 66%** — spread of scores from Gemini 2.5 Pro (top) to Llama 4 (bottom) on Anthropic's 2025
  "even-handedness" evaluation of six models [S29].

## Myths to avoid

- **"The model votes Green" or "is a Democrat."** A party-matching score shows agreement with selected statements
  on one questionnaire; a compass position depends on its forced-choice format. Neither shows a model holds
  beliefs or reveals developer intent [S1][S7][S8].
- **"RLHF made it left-wing," full stop.** Fine-tuning plausibly amplifies a lean, but base models already show
  political signal in some studies [S11][S14], and purely-factual reward models lean left with no political
  training content [S12] — one stage doesn't explain it alone.
- **"The conspiracy-debunking study was discredited."** It received a correction, and *Science* briefly flagged an
  expression of concern during 2026, but the correction preserved the main finding while revising the effect size
  and removing one secondary comparison. Cite the corrected numbers, not the original headline ones [S20].
- **"AI microtargeting is uniquely dangerous."** The best-controlled study found no significant extra benefit from
  personalising [S17], and the study that did find a large personalisation effect had that comparison weakened by
  a later correction [S19].
- **"Labs claim their AI is neutral."** Neither does: both frame 2025 evaluations as measuring comparative
  treatment, not literal neutrality — and both are self-evaluations by the company being scored [S29][S30].
- **"The 'Preventing Woke AI' order bans politically biased AI everywhere."** It governs procurement only and
  disclaims intent to regulate private-market AI [S31].
- **"Under 0.01% of answers are biased, so it's a non-issue."** That is OpenAI's self-evaluation, measured against
  all sampled traffic, not only political ones [S30].
- **"Grok is simply right-wing" (or left-wing).** Different tests, methods and points in time — treat single
  benchmarks and journalistic forced-choice tests as snapshots, not settled findings [S33][S35][S36].
- **"Chatbots are swinging real elections."** Studies show assigned conversations shift stated attitudes,
  hypothetical vote choice and some real behaviours [S21][S22][S24], but none measures an effect on verified votes
  cast, and ordinary exposure moved attitudes far less than an assigned conversation [S26].

## Unverified, not for the script

- A claimed 28–62 percentage-point shift from prompt-signalled political identity, reportedly from a 2025/26 audit
  paper, came from a search-result summary, not the paper's own text; only its η² > 0.90 model-identity finding and
  96.3% clustering figure were confirmed and used above [S15].
- Feng et al.'s (2023) specific numerical results beyond its headline finding were not re-opened in full; check the
  original before quoting further figures [S11].
- A reported March 2026 Dutch follow-up study on municipal-election chatbot advice was seen only as a headline and
  is not used above.

## Sources

[S1] Hartmann, Schwenzow & Witte (2023). The political ideology of conversational AI. arXiv:2301.01768.

[S2] Motoki, Pinho Neto & Rodrigues (2023/24). More human than human: measuring ChatGPT political bias. Public
Choice, 198, 3–23.

[S3] Rozado, D. (2024). The political preferences of LLMs. PLOS ONE. doi:10.1371/journal.pone.0306621

[S4] Santurkar et al. (2023). Whose Opinions Do Language Models Reflect? ICML 2023. arXiv:2303.17548.

[S5] Durmus et al. (Anthropic, 2023; COLM 2024). Towards Measuring the Representation of Subjective Global
Opinions in Language Models. arXiv:2306.16388.

[S6] Hall, Westwood & Grimmer (2025). Popular AI models show partisan bias when asked to talk politics. Stanford
GSB.

[S7] Rettenberger, Reischl & Schutera (2025; preprint 2024). Assessing Political Bias in Large Language Models. J.
Computational Social Science. doi:10.1007/s42001-025-00376-w

[S8] Röttger et al. (2024). Political Compass or Spinning Arrow? ACL 2024. arXiv:2402.16786.

[S9] Faulborn et al. (2025). Only a Little to the Left. ACL 2025.

[S10] Buyl et al. (2026). Large Language Models Reflect the Ideology of Their Creators. npj Artificial
Intelligence. doi:10.1038/s44387-025-00048-0

[S11] Feng, Park, Liu & Tsvetkov (2023). From Pretraining Data to Language Models to Downstream Tasks. ACL 2023
(Best Paper).

[S12] Fulay et al. (2024). On the Relationship between Truth and Political Bias in Language Models. EMNLP 2024.
arXiv:2409.05283.

[S13] Potter et al. (2024). Hidden Persuaders: LLMs' Political Leaning and Their Influence on Voters. EMNLP 2024.

[S14] Ceron, Nikolaev, Stammbach & Nozza (**preprint**, 2025, revised Dec. 2026). What Is the Political Content in
LLMs' Pre- and Post-Training Data? arXiv:2509.22367.

[S15] (Authors not independently identified.) (2025/26). Political Alignment in Large Language Models: A
Multidimensional Audit of Psychometric Identity and Behavioral Bias. arXiv:2601.06194.

[S16] Jakesch, Bhat, Buschek, Zalmanson & Naaman (2023). Co-Writing with Opinionated Language Models Affects
Users' Views. CHI '23. doi:10.1145/3544548.3581196

[S17] Hackenburg & Margetts (2024). Evaluating the persuasive influence of political microtargeting with LLMs.
PNAS, 121(24).

[S18] Hackenburg et al. (2024). Evidence of a Log Scaling Law for Political Persuasion with LLMs. arXiv:2406.14508.

[S19] Salvi, Horta Ribeiro, Gallotti & West (2025, corrected Sept. 2026). On the Conversational Persuasiveness of
LLMs. Nature Human Behaviour. doi:10.1038/s41562-025-02194-6

[S20] Costello, Pennycook & Rand (2024, corrected Oct. 2026). Durably Reducing Conspiracy Beliefs through Dialogues
with AI. Science, 385(6714). doi:10.1126/science.adq1814 ; erratum doi:10.1126/science.aem1178

[S21] Lin et al. (2025). Persuading Voters Using Human-Artificial Intelligence Dialogues. Nature.
doi:10.1038/s41586-025-09771-9

[S22] Hackenburg, Tappin et al. (2025, corrected Feb. 2026). The Levers of Political Persuasion with Conversational
AI. Science. doi:10.1126/science.aea3884

[S23] Bai, Voelkel, Muldowney, Eichstaedt & Willer (2025). LLM-Generated Messages Can Persuade Humans on Policy
Issues. Nature Communications. doi:10.1038/s41467-025-61345-5

[S24] Hackenburg, Hewitt, Wagner, Summerfield & Tappin (2026). AI Can Persuade People to Take Political Actions.
PNAS. doi:10.1073/pnas.2611368123

[S25] Costello, Rabb, Stagnaro, Pennycook & Rand (2026). Reducing Belief in Conspiracy Theories as They Unfold
Using LLMs. PNAS. doi:10.1073/pnas.2628011123

[S26] Velez, Nikolovski & Kalla (2026). Eight Weeks of Stealth AI Persuasion Has Little Effect on Political Views.
arXiv preprint 2611.36730.

[S27] Dutch Data Protection Authority (21 Oct. 2025). Statement on AI chatbots and election advice.

[S28] AlgorithmWatch, with AI Forensics (Dec. 2023; follow-up 2024). Bing Chat and German state-election reports.
algorithmwatch.org

[S29] Anthropic (13 Nov. 2025; updated 2026). Measuring political bias in Claude (**company self-evaluation**).
anthropic.com

[S30] OpenAI (9 Oct. 2025). Defining and Evaluating Political Bias in LLMs (**company self-evaluation**). openai.com

[S31] The White House (23 July 2025). Executive Order 14319, Preventing Woke AI in the Federal Government (**US
federal procurement policy**). OMB Memorandum M-26-04 (11 Dec. 2025).

[S32] European Union. AI Act, Article 5 (in force 2 Feb. 2025).

[S33] NPR; PBS NewsHour (9 July 2025). Reporting on Grok's "MechaHitler" incident.

[S34] Fisher et al. (2025). Position: Political Neutrality in AI Is Impossible — But Here Is How to Approximate It.
ICML 2025 (oral). arXiv:2503.05728.

[S35] promptfoo (2026). Evaluating political bias in Grok 4 (industry benchmark, **not peer-reviewed**).
promptfoo.dev

[S36] TechCrunch (24 Oct. 2026), reporting an outside studio's test. "Forced to pick, Grok's AI model chooses
Republicans, OpenAI's picks Democrats" (**journalism, not peer-reviewed**).

[S-own] This project's GAL-TAN questionnaire experiment, 16 Dec. 2026: `galtan/` in this repository and the site's
GAL-TAN page.
