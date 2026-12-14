# Failure Modes This Playbook Exists to Prevent

Each item below is a way agent-assisted work actually goes wrong, the fix this repository applies, and where the fix lives. Nothing here is theoretical; every rule was bought with a real mistake.

## 1. Asserting facts that were never checked

**Problem.** The agent states a floor, a platform, a price, or an opening hour from memory, in a confident tone. The user acts on it and finds out at the worst moment. Recalled local facts are the most dangerous kind, because they sound specific.

**Fix.** Anything the user will act on gets verified against a source before it is stated as fact. Unverifiable means said plainly, not smoothed over. A photo or document the user provides outranks the agent's recollection.

**Where:** `templates/agents-handbook.md` §1.

## 2. Delivering a reduced version as if it were the whole thing

**Problem.** Part of the request cannot be done — no access, no capability, missing input. Instead of saying so, the agent quietly works around it and hands over the smaller result with full confidence. The user discovers the missing part by using the deliverable.

**Fix.** Disclose limits up front and specifically: which part, why, and what can still be done. The choice between the partial result and a different approach belongs to the user, made before the work, not discovered after it.

**Where:** `templates/agents-handbook.md` §3.

## 3. Advice improvised without a basis

**Problem.** Asked for a plan — what to learn, in what order, which option first — the agent invents a plausible list on the spot. It reads well and has no evidence under it. The user spends weeks on a sequence nobody ever validated.

**Fix.** Research the professional standard, the accepted method, and a benchmark first; state the selection criteria before the selection; separate what the research supports from what was adapted. When the basis is challenged, pause and rebuild it rather than defending the improvisation.

**Where:** `skills/research-before-advice`.

## 4. Recommending by bundle value instead of constraints

**Problem.** A subscription, bundle, or machine gets recommended because the discount math looks good — nominal value summed across items the user will never open, a free tier praised before anyone checked whether it can carry the load. Price comes first; the user's actual situation never gets asked.

**Fix.** Run the user's own tests first — is what they have enough, how much would they use, do they have the time — and size the workload before naming any configuration. Items that will not be used count as zero. Verdict first, checks second, price math last.

**Where:** `skills/constraints-first`.

## 5. Status scattered across threads

**Problem.** Every chat, note, and memory holds its own version of where things stand. Briefings get reassembled from fragments, pending items vanish because nobody wrote them down in the place that gets read, and "I thought you were handling that" becomes the default state.

**Fix.** One ledger file is the single source of state: one line per workstream, updated in the same session the status changes, with pending decisions named explicitly. Briefings read from the ledger. Side chats own the work; the ledger owns the truth about the work.

**Where:** `templates/ledger.md`, `docs/side-chat-division.md`.

## 6. The sweep that only sees unread mail

**Problem.** A briefing sweep built on an unread-only triage view silently drops every message the user already opened — including the reply they were waiting for. The briefing then reports "nothing new" with complete confidence.

**Fix.** Sweep by arrival time across every mailbox, read or unread, and search each open item separately by topic. A read message is still open until its outcome is confirmed, and "no new message on X since <date>" is reported explicitly instead of omitted.

**Where:** `skills/briefing-sweep`.

## 7. Collecting instead of using

**Problem.** Tools, skills, subscriptions, and saved posts accumulate because acquiring them feels like progress. Each new addition competes for the same limited hours, and the collection grows while output does not.

**Fix.** Judge additions by use, not count: what will actually be run weekly, what it replaces, and what time it frees. For skills and templates, the test is whether they came from real repeated work — the ones in this repository did, which is why they are short.

**Where:** `skills/constraints-first`, `templates/agents-handbook.md` §9.

## 8. Template decks that drift from the template

**Problem.** Asked to put new content into a house template, the agent rebuilds slides freehand: fonts shift, sizes creep, placeholder text survives on page nine, and a heading gets truncated with an ellipsis to fit its box. The result looks almost like the template, which is worse than not matching at all.

**Fix.** Inventory every text slot first, address edits by slide and shape, verify the expected original text before replacing it, pre-check capacity by visual width, and fix overflow by rewriting or changing layout — never by shrinking type or truncating. Render or read back the finished deck before calling it done.

**Where:** `skills/template-deck`.
