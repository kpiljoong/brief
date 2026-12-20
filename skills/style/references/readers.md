# Brief readers

Every Brief skill writes for one reader. Edit this file in `shared/`; `python3 scripts/check_skills.py --sync` copies it into each skill.

## Picking the reader

1. **Take the reader from the request:** who will read it, and where (a meeting, a pre-read, a repository, a blog, a talk, a class). "My VP", "the team", "our README", "my thesis committee" each name one.
2. **If the request does not say, and the answer would change the document, ask** in one line before writing. If you cannot ask, write for the person who has to act on the document, and say which reader you assumed.
3. **One reader per document.** When two readers need different things (a decision for leadership, the details for engineers), write for the one who acts and link the rest, or make two documents from the same source that agree with each other.
4. **The reader changes emphasis, never the evidence rules.** The Must rules in `principles.md` hold for every reader.

## Leadership

People who decide, fund or approve: an executive, a director, a steering group.

- **Open with:** the conclusion and the ask (what to decide or do, by when). If there is no ask, say so.
- **They trust:** numbers with a baseline, a fair comparison that includes doing nothing, problems stated plainly with impact, cause and action.
- **Shape:** answer first; a grouped or sequential argument; titles that are claims. A reader finishes in two minutes; detail goes to an appendix.
- **Tone:** plain and specific; no persuasion words, no hedging that hides a problem.
- **Page and deck:** the top band or slide 1 carries the conclusion, the ask and 3-4 key figures; status (on track, at risk, off track) with its reason when it is an update; the last slide repeats the ask, what is given up and when to revisit.
- **They will ask:** what do you need from me, what does it cost, what happens if we do nothing, what could make this wrong, who owns it.

## Team

Colleagues who will work with the thing: teammates, engineers in another team, a new member, a partner team.

- **Open with:** what it is and what it means for them (what changes in their work, what they need to do), then why it exists.
- **They trust:** the code, the data and links they can open; a worked example; decisions with their reasons and the alternatives already ruled out.
- **Shape:** what -> why -> how it works -> what to do next -> where to look. Say what is decided and what is still open; name owners and channels.
- **Tone:** direct and collegial; the team's own terms, defined once for newcomers; no selling.
- **Page and deck:** the first screen says what it is and the one thing the reader should do; then sections by question ("How does a request flow?", "What do I change?"); runnable commands and file paths in code style.
- **They will ask:** how does it work, what does it break, what do I need to change, who do I ask, where is the code.

## Public

Readers with no shared context: users of an open-source project, readers of a blog post, viewers of a talk or a video.

- **Open with:** what it is and why the reader should care, in the first two sentences, then a concrete example or result early.
- **They trust:** things they can check or run: links, commands, benchmark setups with the machine and data, honest limits. They distrust claims without a way to verify them.
- **Shape:** problem -> what it does -> example -> how to start -> limits and where to go next. Skimmable headings.
- **Tone:** plain, friendly, no hype; define every term the reader may not know; no internal names, people or numbers that are not public.
- **A public piece ships finished.** Write it from what is known. What the reader needs but the source lacks (a link, a license, install steps) goes in your reply to the author, never in the file. Say what is not released or not covered without inventing why.
- **Today and later stay apart:** what exists now in the present tense; what is planned as a plan, with its condition ("prebuilt binaries will be attached to releases"). Keep every way to install or start the source gives, even one that works only later.
- **Code a reader copies** fits a GitHub column (about 80 characters a line) and runs as written. Every name in it (package, module, import, function, attribute, flag, URL) comes from the source; where the source lacks one, describe the step in words and put the gap in your reply, never a guess that looks runnable. Keep the dates that decide whether a command works yet (a release date, a pre-release to use until then).
- **Talk or video:** write what will be said as spoken sentences; screens carry few words and one figure each; the script says which screen goes with which sentence.
- **They will ask:** what is it, why should I use it, does it work for my case, how do I try it, what are the catches.

## Academic

Readers in a university: a professor, a thesis committee, reviewers, classmates.

- **Open with:** the question and the contribution: what is new, and what was shown.
- **They trust:** a method someone else could reproduce, results with their uncertainty, citations to prior work, threats to validity stated by the author.
- **Shape:** the venue's structure when it has one (abstract, introduction, related work, method, results, discussion, limitations); otherwise question -> background -> method -> results -> limitations -> conclusion. Figures and tables are numbered, captioned and referred to in the text.
- **Tone:** formal and exact; claims scoped to the evidence ("in our data set", "suggests"); terms defined before use; no marketing language.
- **Page and deck:** a talk opens with the question and the contribution; one result per slide; citations on the slide where the claim is made.
- **They will ask:** what is the contribution, how does it differ from prior work, is the method sound, does the evidence support the claim, what are the limits.
