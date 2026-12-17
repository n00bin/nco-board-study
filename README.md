# NCO Board Study Guide

A phone study app for the **E-5 / E-6 Army promotion board**, built from 30+ Army publications plus the 2019–2026 Army Directives.
It installs to your Android or iPhone home screen, runs **fully offline**, and keeps your progress on your phone —
no account, no app store, nothing to sign up for.

> Unofficial study aid. Not endorsed by the U.S. Army or the Department of Defense. Your board memo and local SOP come first.

**Live app:** https://n00bin.github.io/nco-board-study/

---

## What's new in 3.81

- **Public sources only.** Every card now comes from a publicly available publication with no distribution restriction.
  The Code of Conduct cites Executive Order 10631. More common-task cards are coming from public manuals.
- **Checks its own sources.** Once a day GitHub compares the app with the Army Publishing Directorate. If a newer edition
  is out, that subject says so in the app until its cards are checked.
- **Updates its own cards.** A scheduled Claude task adds, corrects and removes cards from the new text. Nothing goes live
  unless it passes the checks in `scripts/card_bot.py`: a cleared public source, the passage word for word, and matching
  numbers. `data/card_log.json` lists every change.

## What's new in 3.26-3.27

- **Mock Board results** lead with "Drill your misses now", then a short subject list; the missed questions fold away.
- **Flashcard backs** fold the key-point checklist and follow-ups, and long answers use a calmer text size.
- **Browse, the subject picker, Sources, Badges** are compact grouped lists; Search opens with suggestions.
- Lighter page intros, headings and rows across the whole app; the AGSU picture on Uniform folds away.

## What's new in 3.25

- **Cleaner screens.** Home is your score, one Start button, the four tools, and a short list. Today's steps fold
  away until you want them.
- **Mock Board setup** fits on one screen: three short switches, one Start button, and 5-minute / 15 / 25 as chips.
  Sponsor options fold under "Practice with your sponsor".
- **More, Board Day Prep, Settings, Chain of Command and Know Your Army** are grouped, compact lists; rarely used
  settings fold away; Chain of Command shows how many leaders you've filled in.
- Answers and questions use a calmer text size so long answers don't fill the phone.

## What's new in 3.24

- **Hear a model answer on 127 more scenarios** (every Board Core scenario and Sergeant / Staff Sergeant card): a
  30-45 second spoken answer in the shape a board wants, built only from the card's own facts.
- **Only 10 minutes?** One tap on Home: the 30 most important Board Core cards (due ones first), then an optional
  5-minute board.
- **Voice check privacy**: it now says your spoken answer goes to your phone's speech service, and it stays off for
  personal and your-unit questions. Record my answer never leaves the phone.
- Quiz questions built on the fly no longer make the longest choice the right one.

## What's new in 3.23

- **Listen-only Mock Board**: turn it on and you hear each question (and follow-up) instead of reading it, like the real
  board. Tap the speaker to hear it again; the words show when you reveal.

## What's new in 3.22

- **The board asks it different ways.** 453 Board Core questions now have 2-3 alternate wordings ("Explain to the board…",
  "A Soldier asks you… what do you tell them?"), and the Mock Board rotates them, so you practice recalling the answer,
  not recognizing the card.

## What's new in 3.21

- **Start today's session**: one button on Home runs your plan in order; each finished step offers the next one.
- **Follow-ups give a hint, not the answer**: leave out a key point and the board asks "What's the rest of it?" or
  "What else would you do, Sergeant?" The missed point shows only in the answer.
- **Fairer grading**: two of three key points counts as a pass, and several checklists were reworded.
- **The 5-minute board is really 5 minutes** (no follow-ups or second tries) and won't call you board-ready after 5 questions.
- Home is tidier (badges and tips below the four tools), shows if you grade yourself higher than your sponsor does, and
  board-ready counts a sponsor's board double.
- Staff-level trivia (guidon streamers, ASU service stripes) moved out of Board Core; kratom exceptions added.

## What's new in 3.20

- **Duty rosters** (AR 220-45, Apr 2024) and **information security** (AR 380-5, Mar 2022) cards, including CUI replacing
  "FOUO". The last old 2008-manual cards now cite these current regulations.
- **12 more Staff Sergeant cards**: rating with an investigation pending, change-of-rater reports, the leader book, training
  to mastery, FLIPL rights, preparing for and referral counseling, developing NCOs, duty roster complaints, need-to-know.
- **Sergeant and Staff Sergeant scenario decks** in Browse, and a **5-minute board** button.
- **Hear a model answer** on any Mock Board question.
- Board-ready now needs 3 Mock Boards before they count fully, so one great board can't swing your score.
- The "your unit" board member asks what you've filled in first.
- 200 low-yield admin cards moved out of the main deck, and list questions (like map colors) no longer have a
  "said why it matters" box.

## What's new in 3.19

- **Follow-ups that react to your answer**: leave out a key point and the board member asks about exactly that.
- **"This changed" notes** on 30 cards where the rule changed from what Soldiers often heard (BLC for SGT, the AFT,
  waist-to-height, mandatory reporters, Secretary of War, T2COM, and more).
- **Old 2008 Soldier's manual cards retired or moved to current sources** (51 retired, 15 re-sourced to STP 21-1 2025 and
  other current publications). AFT cards now cite the new **ATP 7-22.01 (Mar 2026)**.
- **New cards**: land navigation, M4 basics, SFL-TAP, Army Career Tracker / IPPS-A, and ACS services.
- **Sponsor boards from your actual misses**, a **read-all list** for every subject, and a **printable share kit**
  (QR + install steps + a note for your sponsor).
- Honest Mock Board count ("10 + 2 about your unit"), blank roster questions aren't scored, and "Getting there"
  instead of "Passing" below 75%.
- 70 quiz questions rebalanced so the longest choice isn't a giveaway.

## What's new in 3.18

- **A board member who asks about YOUR unit and your Army**: your chain of command, your unit's history, your
  installation, current events. Graded against what you've written in Board Day Prep.
- **Delivery feedback**: with the voice check on, see your pace (words a minute) and filler words.
- **Start my MOS cards** (My Cards): a few questions about your job become study cards.
- **Sponsor boards stay on your board level** (no Staff Sergeant scenarios for a SGT board), and never two
  "which regulation covers..." questions in one board.
- **Points worksheet**: you don't need BLC to pin on SGT (AR 600-8-19, para 1-34a), but it's worth 150 points.
- New cards: resilience (R2, CSF2/MRT, mental and spiritual readiness), BOSS, the Army Family Action Plan, Total Army
  Sponsorship, the SPOTREP, and BLC/ALC and promotion. Court-martial detail moved out of the main deck.
- Optional daily reminder notification (installed Android app), a weekly "send your progress" nudge, and your name in the
  reporting wording.

## What's new in 3.17

- **25 Sergeant / team-leader scenarios** for SGT boards: first counseling, PCIs, heat and cold injuries, AFT retests,
  corrective training, hazing, SHARP, Red Cross messages, a missing night vision device, OPSEC, and more.
- **Clearer, kinder verdicts**: "Almost board-ready" when your answers are strong but bearing slipped, the same on your
  phone and your sponsor's.
- **Paper boards count**: type in what your sponsor marked on the sheet and it saves like a sponsor board.
- **Points worksheet** shows the rifle + AFT split, and counts resident course weeks and online course hours.
- **One missed day a week won't break your streak.**
- **Mirror**: check your bearing with the front camera during reporting in and drill (nothing is recorded).
- Each board member has a different voice when read aloud. **Sources & editions** screen. Unofficial-study-aid notice.
- 37 cards tightened (shorter answers, better locators), and more near-duplicates kept apart.

## What's new in 3.16

- **"I know it" or "Not sure"** before you flip a flashcard. Cards you were sure of and still missed come back first,
  and your weekly recap shows how often "I know it" was right.
- **Late start? Max 20 new cards a day**, Top 100 first, with an honest note about what you can skip.
- **Points worksheet does the math**: type your rifle hits, AFT score, awards, BLC/ALC and college hours.
- **Print a paper board for your sponsor** (questions, answers, checkboxes, bearing, notes).
- **Share My Cards** with a link, so your unit's smart book can go phone to phone.
- Mock Board: record your answer first and get a "too long / too short" cue; "Drill just these misses";
  the checklist says what passes; no near-duplicate questions in one board.
- Follow-up answers on flashcards stay hidden until you tap; sessions show about how long they take.
- Content: problem-solving steps updated to ADP 5-0, 78 checklists split into short points, heavy cards made lighter.

## What's new in 3.15

- **Promotion Points Worksheet** (Board Day Prep): estimate your points by category and see how far you are from the cutoff.
- **You vs. your sponsor**: sponsor results show how your own grading compares with your sponsor's.
- **15 more Staff Sergeant cards**: T-week, sergeant's time, PCCs/PCIs, NCOER counseling, counseling a team leader,
  feedback (SOAR), a missing weapon, paying for lost property, real-time risk, EO complaints, profiles and the AFT.
- **Board follow-ups on 139 more Board Core cards**, and every Board Core card now says why it matters.
- Board day and the night before show **what to say if you go blank**, right on the plan.
- Grade buttons stay in reach on long cards; voice check says up front that it needs a connection.

## What's new in 3.14

- **A personal app you can share.** The Squad Board and the Unit Pilot page are gone. You can still send your progress to
  your sponsor, and they can run a board on your weak spots from their own phone.
- **Home rebuilt**: your status, one Today's plan, four tools.
- **My Board Memo**: type your unit's reporting wording; the Mock Board shows it at report-in.
- **Retention, Family care plans**, more first aid / CBRN / land nav basics in Board Core, and more Staff Sergeant cards.

## What's new in 3.13

- **Sponsor progress**: send your progress link; your sponsor sees your weak spots and can run a board on
  them. No accounts, nothing stored online.
- **Badges** and a **weekly recap** on Home.
- **Board members with styles**: rapid-fire and "why does that matter?" members, plus a voice check that's on by default.
- **Say why it matters** before you reveal: the checklist grades it.
- **BOSS** and **METL / battle tasks** cards.

## What's new in 3.12

- **The Soldier's Rules** (FM 6-27) and **leader development** (FM 6-22) added.
- **Every Board Core question has a real checklist** (the key fact, why it matters, the source) and is asked the
  way a board member would say it.
- **Sponsor boards send back your bearing grades**, not just the score.
- **Straight answers**: a board with shaky bearing leads with "Not board-ready yet"; after "Recommended" the app
  stops pushing study and points you to what's next (BLC or ALC).
- Prep for **world affairs** questions, which title to use for the Secretary of War/Defense, and a starter question for your MOS.

## What's new in 3.11

- **Honest Mock Board verdict**: a high score with shaky bearing or a missed required scenario now says "Not board-ready yet."
- **Real checklists** on list questions (one box per item) and delivery points on every personal question.
- **Staff Sergeant pack**: T-weeks and training schedules, sergeant's time, reception and integration counseling,
  rater duties, sub-hand receipts, squad risk management, and developing team leaders.
- **After your board**: next steps for recommended and not recommended (counseling, a plan, what to fix).
- **Records & What to Bring** checklist, sponsor notes on shared boards, and spoken wording on more questions.

## What's new in 3.10

- **Updated to AR 608-1 (May 2026), "Soldier and Family Readiness"**: Army Community Service is now one access point
  of the SFR system. 30 cards were updated and 19 outdated ones retired (the old ACS logo, FRG rules now in AR 600-20).
- **Every Board Core card has a key-point checklist**, so the voice check and grading work everywhere.
- **Staff Sergeant scenarios**: rating your team leaders, acting platoon sergeant, fixing a squad's counseling program.
- **Calm board day**: no percentage on board morning, just what to do.
- **Sponsor boards come home**: your sponsor can send the results back, so they're saved in your history.
- **After your board**: one tap to log how it went (stays on your phone; sharing is optional).

## What's new in 3.9

- **Day 1 starts in the board room**: Board 101 opens with what happens when you walk in and how to answer.
  Home asks up front whether you're going to the SGT or SSG board.
- **Suicide prevention** (AR 600-92): ACE, lethal means safety, crisis management, welfare checks, the Military
  Crisis Line (988, press 1), and three new scenarios, including what to do after a suicide in your unit.
- **26 personal questions** with coaching and a fictional example answer, plus "What is a board sponsor?"
- **Send a board to your sponsor**: Mock Board sends a link; your sponsor runs the same questions on their phone.
- "Advanced" tag on the harder cards (they come later on SGT boards), one board-ready score everywhere,
  voice check that stays on once you use it, and better search.

## What's new in 3.8

- **One readiness number** on Home: board-ready %, with a card explaining how it's figured.
- **Mock Board adapts**: a good answer gets the board's follow-up; a miss comes back later in that member's turn
  for a second try. No opening statement drafted yet? The intro is scored against a short checklist instead.
  Boards no longer repeat a theme (like a SHARP scenario plus a Restricted Report card).
- **Example answers** (fictional Soldier) for the personal questions, and an **AGSU coat sketch** on Uniform Inspection.
- **Current changes**: TRADOC is now T2COM, the kratom ban (AD 2026-14), AR 750-1 (April 2026) maintenance and PMCS,
  SGLI/FSGLI, the Charge to the Newly Promoted NCO (key points), and the Secretary of War title.
- More of the 2008 STP 21-24 deck retired; what's left stays in its own subject, out of the "All" drill.

## What's new in 3.7

- **Calm final days** — on board day and the night before, Today's plan stops adding new cards and lessons: just
  reporting, uniform, your opening statement, and the night-before cram. Starting late (board within 10 days, under
  half of Board Core seen)? The plan switches to the **Top 100** highest-yield cards.
- **Honest Ready? score** — counts the Board Core cards you got right last time (not just the ones you've seen), and
  Mock Board scores only count as far as your coverage goes.
- **Which board?** — pick SGT or SSG in Settings and the other rank's numbers drop out.
- **Mock Board** — one card per topic (no more three Restricted Report cards in one board), spoken wording for
  quiz-style questions, a **facing-movements** step before you sit, plain "board member 2 will ask about..." lines,
  and an optional **voice check** that listens and pre-ticks the key points you said (Chrome; you still make the call).
  Key-point checklists now cover over 200 Board Core answers.
- **New subjects** — Board Know-How (if you freeze, asking for a repeat, records, what to bring), "Tell us about
  yourself" as a card, AR 385-10 safety (2023), Total Army Sponsorship (AD 2019-33), and TSP & the Blended
  Retirement System.
- **What Changed Recently** page (AFT, Combat Field Test, waist-to-height, grooming, tattoos, EO, ADP 3-0) and a
  **still-to-look-up** checklist on Know Your Army.
- **Daily reminder** — Settings adds a daily study reminder and a weekly sponsor-board reminder to your calendar.
- **Reports without an account** — the ⚑ flag sends a card report through your phone's share sheet.
- Lesson names say what's in them; Learn progress counts your board path, not every lesson in the app.
- Fixes: Code of Conduct signed by Eisenhower (not Truman), OPORD paragraph 4 is Sustainment, DA Form 705, METT-TC(I);
  eight cards of retired 2008 doctrine removed.

**iPhone:** open the link in Safari, tap Share, then **Add to Home Screen**.

## What's inside

- **Board 101** — what a promotion board is: eligibility, who sits on the board, what they look for, how they
  vote, promotion points and cutoff scores (AR 600-8-19, March 2026). First track in Learn Mode.
- **What Would You Do?** — 56 situational leadership scenarios (SHARP, suicide prevention, substance abuse, EO,
  hazing, Article 31, illegal orders, casualty care, ...) with a model answer, the governing regulation, and
  the board's follow-up questions. Mock Board mixes them into every board.
- **Sponsor mode & record-and-replay** — hand the phone to your sponsor (they see the answer and grade you), or record
  your own answer and play it back to hear your delivery. Recordings stay on the phone.
- **Know Your Army & Your Job** — prompts and notes for your unit, your MOS, your installation, and current events.
- **Personal questions** — coaching for "Why should we recommend you?", "Biggest weakness?" and more, a sample opening
  statement, and a "What the board room is like" page built from AR 600-8-19.
- **More staple subjects** — property accountability (AR 735-5, 2026), uniform placement (DA PAM 670-1), M249/M240/pistol
  basics, and more Army history.
- **Today's plan & Ready? check** — one daily plan (next lesson, reviews, new cards, a Mock Board) and a board-readiness
  score with your weakest subjects. With a board date set, every card you've studied comes back for one last review
  in the final days, and board week adds a Final-Week Review of your weakest cards.
- **Board date countdown** — set your board date in Settings; Home shows days left and a daily Board Core pace.
- **Staple board subjects** — customs & courtesies (AR 600-25, 2026), flags & streamers (AR 840-10, 2025),
  drill & ceremony (TC 3-21.5), awards (AR 600-8-22, 2026), the NCOER (AR 623-3, 2025), and NCO history &
  duties (TC 7-22.7, 2025 + The Army Blue Book).
- **Board Core (start here)** — about 575 must-know questions boards ask most, each with a one-line **why it matters**, pulled from every
  publication. Mock Board, the night-before cram, and Learn Mode's Board Core track use it by default;
  "All Publications" keeps the full deep set (about 1,850 cards) for when you want detail.
- **Learn Mode (start from scratch)** — a guided path of bite-sized lessons that **teach** the material
  first (with a plain-English overview of each publication), then **practice** it. Begins with the
  fundamentals (Army Values, ranks, chain of command, creeds, Code of Conduct), then each publication.
  Tracks which lessons you've completed. *Use this if you're new; use the drills below once you know it.*
- **Flashcards with spaced repetition** — grade each card **Missed it / Got it / Easy**; the app reschedules
  it automatically (miss it → comes back soon, know it → comes back later) and surfaces what's *due*.
- **Quiz** — multiple-choice, scored, with instant right/wrong feedback. Pick 10, 20, or all questions.
- **Mock Board** — a timed oral-board simulation. **Full board** mode rehearses the whole thing: report in, "tell the
  board about yourself," the questions (with the board's **follow-up questions sprung on you** after you answer),
  then report out. Answer out loud, self-grade, and get a score, a bearing & delivery check, and your **weakest subjects**.
- **Drive Mode** — hands-free auto-play audio: reads the question, pauses for you to answer aloud, reads
  the answer, advances. Keeps the screen awake. Study during PT or the drive in.
- **Type answers** — fill-in-the-blank recall (toggle on the flashcard screen), plus **Leech focus**
  (cards you keep missing) and a **Night-before cram**.
- **Read-aloud** — the phone speaks the question and answer.
- **Board Day Prep** — a fill-in **chain-of-command roster** (becomes quiz questions), an **AR 670-1
  uniform inspection checklist**, a **how-to-report-to-the-board** guide, and an **opening-statement** draft.
- **My Cards** — add your unit's smart-book questions (command policy, local SOPs).
- **Daily goal & streak**, **Browse** by publication, full-text **Search**, and **Backup/restore**
  (export your progress to a file and move it to a new phone).

Content covers **44 subjects from 35+ publications plus the 2019–2026 Army Directives** with **about 1,850 cards** — most fact-checked page-by-page against the
source PDFs, with a page citation on each card (the Army Values, Code of Conduct, MDMP/TLP, warfighting
functions, SHARP reporting, the AFT and Combat Field Test, the General Orders, the Soldier's & NCO Creeds, and much more).

---

## Get it on your phone

The app is live at **https://n00bin.github.io/nco-board-study/** (a permanent link). Open it on your phone:
**Android (Chrome):** menu ⋮ → Install app. **iPhone (Safari):** Share → Add to Home Screen. It works offline after the first open.
In the app, More → Share & QR code → *Print a one-page share kit* gives you a QR handout.

## Host your own copy (optional)

Phones can only "install" a web app when it's served over a secure (`https`) web address, so we put the
`app` folder online for free first. The simplest option needs **no account**:

### Option A — Netlify Drop (no account, instant)
1. On your computer, open **https://app.netlify.com/drop** in a browser.
2. Drag the **`app`** folder (this folder) onto the page.
3. It uploads and gives you a link like `https://random-name.netlify.app`.
4. On your **phone**, open that link in **Chrome**.
5. Tap Chrome's **⋮ menu → "Add to Home screen"** (or "Install app"). Confirm.
6. Open it from your home screen like any app. It now works **offline**.

> The free Netlify link can expire after about an hour unless you make a free account. If you want a
> permanent link, make the free account when it prompts you, or use Option B.

### Option B — GitHub Pages (permanent, free, needs a free GitHub account)
1. Create a repository and upload the contents of the `app` folder to it.
2. In the repo: **Settings → Pages → Build from branch → `main` / root → Save**.
3. After a minute you get a permanent link like `https://yourname.github.io/your-repo/`.
4. Open it on your phone in Chrome and **Add to Home screen** (same as above).

### Preview on your computer first (optional)
From inside the `app` folder, run one of these, then open the printed address:
```
python -m http.server 8000
```
Go to `http://localhost:8000`. (Service-worker offline mode only activates over `https` or `localhost`,
so test offline behavior on the phone after installing.)

---

## How to study

- Tap **Flashcards** → pick **Board Core** (recommended), All Publications, or one subject → tap the
  card to flip → grade it **Missed it / Got it / Easy**. Missed cards come back soon; easy ones much later.
- Tap **Quiz** → pick a subject → choose how many questions → answer.
- The home screen and each subject show a **mastery bar**. A card counts as "mastered" once you've
  gotten it right enough times that it's scheduled a week or more out.
- **More → Backup & restore → Danger zone** lets you reset progress (export a backup first).

---

## Adding or changing study content

All questions live in one plain-text file: **`data/content.js`**. You don't need to touch any other file.
Each card looks like this:

```js
{ id:"ar600-20-01", pub:"ar600-20", topic:"Chain of Command",
  q:"What Army Regulation covers the Army Command Policy?",
  a:"AR 600-20",
  ref:"AR 600-20",
  choices:["AR 600-20","AR 670-1","AR 350-1","AR 27-10"], answer:0 },
```

- `pub` must match one of the publication `id`s listed at the top of the file.
- `choices` + `answer` are **optional** — include them to write a custom multiple-choice question
  (`answer` is the position of the correct choice, starting at 0). Leave them out and the quiz builds
  choices automatically.
- Add `flashOnly:true` to long passages (creeds, etc.) so they only appear as flashcards, not quizzes.

- Add `core:true` to a card to put it in **Board Core** (the default Mock Board / cram / Learn set).

Bump `meta.version` at the top of `data/content.js` when you publish (it shows on the launch screen and under
More). After editing, raise the number in the `CACHE` name in **`sw.js`** (e.g. `ncoboard-v7` → `ncoboard-v8`)
so phones pick up the new content next time they're online, then re-upload the folder.

---

## A note on accuracy

Cards were written from the source publications and checked page by page against the PDFs; most
cards cite the page they came from. Army publications change, so a few things to know:

- The fitness-test cards follow the **Army Fitness Test (AFT)**, the test of record since 1 June 2025
  (AR 350-1, June 2025; TC 7-21.13, September 2025).
- Two source PDFs are old editions: **ADP 3-0 (2011)** and **STP 21-24 (2008)**. Cards that taught
  replaced doctrine from them were rewritten from current publications or removed.
- Grooming cards include the 2025 Army Directives that changed AR 670-1: **AD 2025-13** (facial hair) and
  **AD 2025-18** (hair, cosmetics, nails, earrings, AGSU wear), plus the 2026 directives: **AD 2026-13** (body
  composition by waist-to-height ratio), **AD 2026-09** (sideburns, religious accommodation), and **AD 2026-07**
  (Combat Field Test). Each card cites its directive.
- Always follow your board's appointment memo and local SOP. Spot an error? Use the flag on any card.
