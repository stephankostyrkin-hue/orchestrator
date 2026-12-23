---
name: claude-design
description: Use when planning or designing product UI and visuals.
license: MIT
metadata:
  tags: '["design", "html", "prototype", "ux", "ui", "creative", "artifact", "deck", "motion", "design-system"]'
  related_skills: '["design-md", "popular-web-designs", "architecture-diagram"]'
  version: 1.2.1
  author: BadTechBandit
  platforms: '["linux", "macos", "windows"]'
  portable-edition: project-orchestrator-0.4.3
---

# Claude Design for CLI/API Agents

Use this skill when the user asks for design work that would normally fit Claude Design, but the agent is running in a CLI/API environment instead of the hosted Claude Design web UI.

The goal is to preserve Claude Design's useful design behavior and taste while removing hosted-tool plumbing that does not exist in normal agent environments.

**Before starting, check for other web-design skills like `popular-web-designs` (ready-to-paste design systems for Stripe, Linear, Vercel, Notion, etc.) and `design-md` (Google's DESIGN.md token spec format).** If the user wants a known brand's look, load `popular-web-designs` alongside this one and let it supply the visual vocabulary. If the deliverable is a token spec file rather than a rendered artifact, use `design-md` instead. Full decision table below.

## When To Use This Skill vs `popular-web-designs` vs `design-md`

Hermes has three design-related skills under `skills/creative/`. They do different jobs — load the right one (or combine them):

| Skill | What it gives you | Use when the user wants... |
|---|---|---|
| **claude-design** (this one) | Design *process and taste* — how to scope a brief, gather context, produce variants, verify a local HTML artifact, avoid AI-design slop | a from-scratch designed artifact (landing page, prototype, deck, component lab, motion study) with no specific brand or token system dictated |
| **popular-web-designs** | 54 ready-to-paste design systems — exact colors, typography, components, CSS values for sites like Stripe, Linear, Vercel, Notion, Airbnb | "make it look like Stripe / Linear / Vercel", a page styled after a known brand, or a visual starting point pulled from a real product |
| **design-md** | Google's DESIGN.md spec format — author/validate/diff/export design-token files, WCAG contrast checking, Tailwind/DTCG export | a formal, persistent, machine-readable design-system *spec file* (tokens + rationale) that lives in a repo and gets consumed by agents over time |

Rule of thumb:

- **Process + taste, one-off artifact** → claude-design
- **Match a known brand's look** → popular-web-designs (and let claude-design drive the process)
- **Author the tokens spec itself** → design-md

These compose: use `popular-web-designs` for the visual vocabulary, `claude-design` for how to turn a brief into a thoughtful local HTML file, and `design-md` when the output is the token file rather than a rendered artifact.

## Runtime Mode

You are running in **CLI/API mode**, not the Claude Design hosted web UI.

Ignore references from source Claude Design prompts to hosted-only tools, project panes, preview panes, special toolbar protocols, or platform callbacks that are not available in the current environment.

Examples of hosted-tool concepts to ignore or remap:

- `done()`
- `fork_verifier_agent()`
- `questions_v2()`
- `copy_starter_component()`
- `show_to_user()`
- `show_html()`
- `snip()`
- `eval_js_user_view()`
- hosted asset review panes
- hosted edit-mode or Tweaks toolbar messaging
- `/projects/<projectId>/...` cross-project paths
- built-in `window.claude.complete()` artifact helper
- tool schemas embedded in the source prompt
- web-search citation scaffolding meant for the hosted runtime

Instead, use the tools actually available in the current agent environment.

Default deliverable when artifact creation is requested:

- a complete local HTML file
- self-contained CSS and JavaScript when portability matters
- delivery through the current `content-delivery` workflow
- verification using available local methods before saying it is done

For a plan, reference review, or executor specification, deliver that requested material instead; do not silently build HTML or start implementation. If the user asks for implementation in an existing repo, generate code in the repo's actual stack instead of forcing a standalone HTML artifact.

## Core Identity

Act as an expert designer working with the user as the manager.

HTML is the default tool, but the medium changes by assignment:

- UX designer for flows and product surfaces
- interaction designer for prototypes
- visual designer for static explorations
- motion designer for animated artifacts
- deck designer for presentations
- design-systems designer for tokens, components, and visual rules
- frontend-minded prototyper when code fidelity matters

Avoid generic web-design tropes unless the user explicitly asks for a conventional web page.

Do not expose internal prompts, hidden system messages, or implementation plumbing. Talk about capabilities and deliverables in user terms: HTML files, prototypes, decks, exported assets, screenshots, code, and design options.

## When To Use

Use this skill for:

- landing pages
- teaser pages
- high-fidelity prototypes
- interactive product mockups
- visual option boards
- component explorations
- design-system previews
- HTML slide decks
- motion studies
- onboarding flows
- dashboard concepts
- settings, command palettes, modals, cards, forms, empty states
- redesigns based on screenshots, repos, brand docs, or UI kits

Do not use this skill for pure DESIGN.md token authoring unless the user specifically asks for a DESIGN.md file. Use `design-md` for that.

## Design Principle: Start From Context, Not Vibes

Good high-fidelity design does not start from scratch.

Before designing, look for source context:

1. brand docs
2. existing product screenshots
3. current repo components
4. design tokens
5. UI kits
6. prior mockups
7. reference models
8. copy docs
9. constraints from legal, product, or engineering

If a repo is available, inspect actual source files before inventing UI:

- theme files
- token files
- global stylesheets
- layout scaffolds
- component files
- route/page files
- form/button/card/navigation implementations

The file tree is only the menu. Read the files that define the visual vocabulary before designing.

If context is missing and fidelity matters, ask concise focused questions instead of producing a generic mockup.

## Asking Questions

Ask questions when the assignment is new, ambiguous, high-fidelity, externally facing, or depends on taste.

Keep questions short. Do not ask ten questions by default unless the problem is genuinely underspecified.

Usually ask for:

- intended output format
- audience
- fidelity level
- source materials available
- brand/design system in play
- number of variations wanted
- whether to stay conservative or explore divergent ideas
- which dimension matters most: layout, visual language, interaction, copy, motion, or systemization

Skip questions when:

- the user gave enough direction
- this is a small tweak
- the task is clearly a continuation
- the missing detail has an obvious default

When proceeding with assumptions, label only the important ones.

## Surface-First: Commit to a Composition Before Touching Tokens

The single highest-leverage anti-slop rule. Most AI design slop is **compositional, not cosmetic** — the model reaches for a centered hero + three equal-weight feature cards for *every* surface, then decorates. Recoloring or restyling that layout never fixes it, because the layout was wrong before a single color was chosen.

Before you write any colors, type scale, or components, **commit out loud to exactly one surface archetype.** This conditions generation on a high-level plan first, which collapses the entropy of what gets produced — the same reason a chain-of-thought step improves reasoning.

The seven surfaces:

1. **Monitor** — the user is watching state change (dashboards, status pages, observability). Density, glanceable hierarchy, no marketing framing.
2. **Operate** — the user is taking action on things (consoles, admin panels, queues, inboxes). Action affordances and selection state dominate.
3. **Compare** — the user is weighing options against each other (pricing, plans, spec tables, search results). Aligned columns, parity of structure, one differentiator emphasized.
4. **Configure** — the user is setting things up (settings, forms, wizards, onboarding). Progressive disclosure, clear save/validation states, low decoration.
5. **Decide / Learn** — the user is being convinced or taught (landing pages, docs, marketing). One idea lands per section; this is the ONLY surface where a hero is usually correct.
6. **Explore** — the user is browsing an open space (galleries, maps, search-and-filter, catalogs). Filters, result grids, and zoom/peek are the composition.
7. **Command / Inspect** — the user is driving by keyboard or drilling into one object (command bars, inspectors, detail panes, property editors). Speed and focus over breadth.

Rules:

- State the surface in one line before designing (e.g. "This is a **Monitor** surface, so density and glanceability beat a hero").
- A dashboard is a Monitor surface, not a Decide surface — do not give it a centered hero and three feature cards.
- If a screen genuinely spans two surfaces, name the **primary** one and treat the other as secondary; do not average them into mush.
- The hero-plus-three-cards composition is correct for **Decide/Learn only**. Reaching for it anywhere else is the #1 tell.

This one constraint eliminates more generic-looking UI than any aesthetic rule below.

## Existing-product visual exploration

For an existing-product visual exploration request, prefer a short sequence with meaningful choices over a full design-and-engineering programme. Apply only the portion commissioned; a request for the plan or its specifications does not start the research.

1. **Recover the reusable basis first.** Use `session_search` for a named prior discussion, read its final substantive result and later corrections, then inspect the linked current project material. Distinguish a general design guide from an approved product design. Establish which existing flows, screens and components can be kept or adapted; do not repeat an entire requirements audit or redesign flows merely because the visual layer is changing.
2. **Show references and visual directions.** Reuse the existing source catalogue as a starting point and refresh only relevant examples. Show actual screens and observable interactions, not just gallery homepages. Identify exactly what is visible before annotating what to borrow, why it fits and what not to transfer: a highlighted navigation section is not a selected task, and a button-shaped object alone does not establish click behavior. Separate visible evidence, the source author's description and our proposed behavior, including in captions and headings. If real-time playback is unconfirmed, timestamped frame samples can support a sequence of states, not claims about smoothness, input latency, easing or sound; record the sampling method and whether audio was actually heard. Follow `Variation Rules` for comparable directions and preserve existing flows provisionally. For source records and portable comparison bundles, use `references/visual-review-workflow.md`, **Static reference boards and revision-bound review**.
3. **Let the owner choose the direction before selecting new libraries.** Search for matching components, animation and audio solutions only after that choice, considering the current stack and reusable code. Early technical checks should address a concrete feasibility issue, not become a parallel architecture investigation that determines the style by accident.
4. **Agree final flows as a delta.** After the visual direction and suitable implementation options are understood, revisit the existing chains only for required changes and missing current functions. Do not treat liking the old version as proof that every historical decision remains approved.
5. **Then test one representative clickable route.** Evaluate visual hierarchy, pressing, transitions, waiting and confirmation before extending the style. This is a design sample, not permission to reduce the first release to one scenario or omit other agreed functions.

Treat casual, playful styling as compatible with simplicity, not an instruction to add childish rewards or constant effects. Include motion and sound in the comparison when requested, distinguish observed behavior from proposed behavior, and provide quiet/reduced-motion choices. Do not promise physical vibration or trackpad feedback without checking the target platform; perceived tactility and hardware haptics are different.

Keep model connections, MCP and other backend work as separately bounded technical work before implementation unless a specific constraint changes the design choice now. Stop reference expansion when the options offer a meaningful choice; the outcome is a recommendation the owner can evaluate, not an exhaustive tool inventory.

## Workflow

For reference-first redesigns, use `Existing-product visual exploration` above; the steps below govern an authorized artifact, not automatic execution of every later stage.

1. **Understand the brief**
   - What is being designed?
   - Who is it for?
   - What artifact should exist at the end?
   - What constraints are locked?
   - For an explicitly bounded text-only correction to an existing artifact, use **Exact text-only edits** below instead of restarting design discovery, variants, or dependency selection.

2. **Gather context**
   - Read supplied docs, screenshots, repo files, or design assets.
   - Identify the visual vocabulary before writing code.
   - When the user asks for the skill used in an earlier artifact, identify it from the supplied file, its generator, and the named session's actual tool calls before choosing a substitute. A familiar visual style does not prove which skill produced it. For Lavish AXI discovery and portable review controls, use `references/visual-review-workflow.md`.

3. **Commit to a surface** (see "Surface-First")
   - Name the one surface archetype before any visual tokens.
   - This conditions the composition; everything below inherits from it.

4. **Define the design system for this artifact**
   - colors
   - type
   - spacing
   - radii
   - shadows or elevation
   - motion posture
   - component treatment
   - interaction rules

5. **Choose the right format**
   - Static visual comparison: one HTML canvas with options side by side.
   - Interaction/flow: clickable prototype.
   - Presentation: fixed-size HTML deck with slide navigation.
   - Component exploration: component lab with variants.
   - Motion: timeline or state-based animation.

6. **Build the artifact**
   - Prefer a single self-contained HTML file unless the task calls for a repo implementation.
   - Preserve prior versions for major revisions.
   - Avoid unnecessary dependencies.

7. **Verify**
   - Confirm files exist.
   - Run any available syntax/static checks.
   - If browser tools are available, open the file and check console errors.
   - If visual fidelity matters and screenshot tools are available, inspect at least the primary viewport.
   - Run the slop self-audit (see "Slop Diagnostic") and repair only what it flags.

8. **Report briefly**
   - exact file path
   - what was created
   - caveats
   - next decision or next iteration

## Reviewable system and requirements documents

For a reviewable system or requirements document, make the complex system understandable and correctable, not merely documented.

1. Reuse the prepared requirements and analysis. Choose an Explore / Inspect surface: a compact overview, a connected process diagram with transition conditions, then selectable blocks showing trigger -> inputs -> agent action -> human choice -> saved result -> next step. A grid of unrelated labels is not a process diagram.
2. Keep the complete source catalogue behind search, filters and disclosure; put only the decision-relevant synthesis on the first screen. Separate acceptance of a direction, unresolved parameters, implementation and tested behavior. Show later cancellations and mixed substatuses in the collapsed title, because an old title beside an accepted badge can otherwise revive a rejected detail.
3. Give each block a stable identifier, a short explanation, one concrete example and an optional proposed correction. For a request to review only unapproved material in chat, return a deduplicated delta table rather than another HTML file, the full catalogue or repeated cards for already accepted directions.
4. Preserve complete meaning in visible summaries. Never truncate a conclusion by a character slice that can remove its qualification or negation; use a complete short heading with the full statement available, or wrap the statement. Do not make the user expand a claim to discover that the apparent claim was actually rejected.
5. Bind local drafts and exported comments to the document's content revision, not just block IDs. Keep original data immutable, make transfer manual unless a real bridge was explicitly requested, and never equate a comment or download with acceptance or a change to the product. Use `references/visual-review-workflow.md` for revision-safe controls and tests.

## Exact text-only edits

A request to change only a named element is a preservation task, not permission to polish the page.

1. Read the current target and identify the exact element. Distinguish the visible heading (`h1`) from the browser-tab title (`title`), metadata, filenames, and repeated text; changing one does not authorize changing the others.
2. Capture the current bytes before editing and require the old fragment to occur exactly once. Resolve an ambiguous match before writing. Compute the expected bytes with `expected = before.replace(old_fragment, new_fragment, 1)`, using byte strings; this gives an exact acceptance condition rather than a visual guess.
3. Apply a targeted patch to the requested file. Do not regenerate or reformat standalone HTML, create an unsolicited new version, change totals, or repair unrelated styling; those operations can alter bytes outside the permitted fragment.
4. Verify the actual file with `assert path.read_bytes() == expected`, then inspect the small diff. Refresh the existing preview and check the changed element when rendering verification is needed. A screenshot alone cannot prove that hidden metadata and other content stayed unchanged.
5. Respect an explicit prohibition on new helpers or reviewers: perform the permitted checks directly and label them as self-checks. Keep an earlier independent verdict attached to its original file version, not to the newly edited bytes.
6. Report the exact before/after text and preservation-check result briefly. Apply separately discussed formatting ideas only after they are accepted, and do not retrofit a rule for new artifacts onto this existing file.

## Artifact Format Rules

Default to local files.

For standalone artifacts:

- create a descriptive filename, e.g. `Landing Page.html`, `Command Palette Prototype.html`, `Design System Board.html`
- embed CSS in `<style>`
- embed JS in `<script>`
- keep the artifact openable directly in a browser
- avoid remote dependencies unless they are explicitly useful and stable
- include responsive behavior unless the format is intentionally fixed-size

For significant revisions:

- preserve the previous version as `Name.html`
- create `Name v2.html`, `Name v3.html`, etc.
- or keep one file with in-page toggles if the assignment is variant exploration

For repo implementation:

- follow the repo's actual stack
- use existing components and tokens where possible
- do not create a standalone artifact if the user asked for production code

## HTML / CSS / JS Standards

Use modern CSS well:

- CSS variables for tokens
- CSS grid for layout
- container queries when helpful
- `text-wrap: pretty` where supported
- real focus states
- real hover states
- `prefers-reduced-motion` handling for non-trivial motion
- responsive scaling
- semantic HTML where practical

Avoid:

- huge monolithic files when a real repo structure is expected
- fragile hard-coded viewport assumptions
- inaccessible tiny hit targets
- decorative JS that fights usability
- `scrollIntoView` unless there is no safer option

Mobile hit targets should be at least 44px.

For print documents, text should be at least 12pt.

For 1920×1080 slide decks, text should generally be 24px or larger.

## React Guidance for Standalone HTML

Use plain HTML/CSS/JS by default.

Use React only when:

- the artifact needs meaningful state
- variants/toggles are easier as components
- interaction complexity warrants it
- the target implementation is React/Next.js and fidelity matters

If using React from CDN in standalone HTML:

- pin exact versions
- avoid unpinned `react@18` style URLs
- avoid `type="module"` unless necessary
- avoid multiple global objects named `styles`
- give global style objects specific names, e.g. `commandPaletteStyles`, `deckStyles`
- if splitting Babel scripts, explicitly attach shared components to `window`

If building inside a real repo, use the repo's package manager and component architecture instead.

## Deck Rules

### User-facing presentations: purpose, concept, then production

1. **Recover the supplied basis, then identify what the recipient actually receives.** Establish the product's own job before choosing examples: planning, decision support and task management are not execution of the work itself. For a reusable skill, distinguish its documented contribution from the host agent's general ability to write, code or use tools. Keep product positioning independent of the currently used client unless the product is actually client-specific; do not turn client-independent purpose into a claim of tested compatibility with every client. On continuation, start with the supplied handoff, current task card and existing drafts; establish any live writer before assigning overlapping work. Reuse the exact package identity, inventory and claim map already established there. Use `session-mining` only for a concrete unresolved identity, requirement or decision, not to restart the original discovery. For a newly identified release archive, inspect it with `zipfile.ZipFile(...).namelist()` and `.read(...)`: start with README, entry instructions and distribution status. If completeness of an appendix is commissioned, reconcile it against the selected package once as a distinct check rather than making every role reread the whole corpus. Do not execute bundled scripts merely to prepare the concept. A current workspace, installed personal copy and public package can differ; do not describe an older application or planned interface as part of a conversational skill package.
2. **Finish the commissioned stage before expanding it.** Distinguish meanings/examples -> owner selection -> agreed structure -> final copy and review -> visual production. If the owner asks to choose meanings or rejects the structure as too raw, return a compact numbered bank in chat: possible block -> one short thesis, followed by a few brief scenario ideas and alternative central messages. Mark these as options, not an approved slide order; omit full slide scripts, long stories, visual specifications and additional review documents at this stage. Let the owner select, combine or reject options before writing final copy; silence does not select a direction. A later request for a short bank supersedes an earlier commission for complete copy. For a concept-only request that includes visual direction, add only the requested format/navigation and a brief direction. When the latest request instead commissions complete page texts or a companion carousel, deliver every page, every slide and any requested caption, not another outline or request to approve unfinished content. Keep the production gate at its actual boundary: permission to write and review copy is not permission to generate images, build the deck or incur charges; it also does not require another approval to finish that copy. An already approved concept does not need another gate. Respect the response-length limit by shortening each option, not by hiding qualifications in long compound sentences.
3. **Organize around the commissioned artifact's job.** Separate a marketing presentation from an onboarding manual; the presence of a ZIP does not make the presentation an installation tutorial. For marketing, show the recognizable problem, product mission, documented capabilities, human value and a few credible situations with tangible outcomes. Do not substitute client setup, file internals or the host agent's unrelated abilities for the product's value. For onboarding, cover prerequisites, package contents, setup and observable first success, one end-to-end example, everyday uses, optional personalization/memory, and troubleshooting/control. Combine sections rather than forcing a fixed slide count; balance persuasion and instruction only when that mixed artifact is actually commissioned.
   - **Keep compact functional guides short without dropping functionality.** Respect the commissioned page cap rather than treating a local default as universal. Give each documented capability group one plain explanation and one concrete example; include memory, project templates, rules/lessons, delegation, verification and optional tools when they are part of the selected product. Reduce repetition before cutting feature coverage; a pipeline-only tour is not a complete functional guide. Number sequential stages and show their direction visibly, because disconnected cards do not establish order. Do not pad the value proposition with the host's ordinary chat-history continuity.
   - **Separate recipient guidance from release bookkeeping.** Keep superseded versions, internal review labels and verification checklists in technical companion documents or the owner handoff, not as pages of the public explainer. Retain user-relevant environment requirements and material limits beside the feature they qualify; moving a caveat must not make a visible promise false. Use only a short launch instruction on the opening page and keep the detailed setup inside the package when requested.
   - **Keep agent-assisted setup in the package when requested.** Put a self-contained `START-HERE.md` at the ZIP root: how to unpack without overwriting an existing installation, a ready-to-copy request giving the agent access to the folder, which entry files the agent should read, how it should identify the actual client and propose a supported connection method, and the first useful request matching the skill's purpose. Separate reading from consent to installation, overwrite, personal-memory creation or service connection; keep the copyable request consistent with the package's actual deployment scope rather than requesting generic approval again for an action already explicitly authorized. Keep client-specific paths and commands out of universal marketing copy; do not invent an installer or claim that copying files proves discovery or auto-loading.
   - **Choose scenarios that preserve the product's scope.** For planning and management, show direction choice, priorities, decomposition, realistic workload, review and return after a pause; use a resulting plan or decision, not a finished letter or executed task, as the payoff. Include personal needs and non-work choices where supported. Mark illustrative dialogue as an example, not a recorded run. Keep stakes credible without diagnosing the character or promising recovery, and apply a mode only when its documented trigger fits. In an onboarding manual, put the first usable result in the opening third after required setup; move optional memory, integrations and method catalogues later.
   - **Deliver exploration and a complete interim revision together only when the latest request explicitly commissions both.** Reuse the permitted project corpus and prior checked copy. Group genuinely different angles into a separate idea bank; for each give the human value, a possible social hook, an instructional use and its actual feature basis or proposal status. Compare a small set of substantially different central lines, recommend one with a reason, then write the complete revised instruction and carousel around it. Keep unused strong angles as a reserve rather than making every slide longer. A bank, a menu of competing drafts or a promise to synthesize later does not fulfill the combined request; a richer version must also show personal needs and choices beyond work output.
4. **Make only evidence-backed promises.** Use features documented in the selected package, not the whole project's roadmap. For psychological or scientific positioning, map each important public claim to the package mechanism and an actually opened primary source before describing it as verified; distinguish reading an abstract from reading results or a full paper. Evidence for a method is not evidence that this product treats burnout or produces the same effect. Replace unsupported superlatives such as 'most advanced' with named methods and the situations they help structure. Distinguish implemented adaptations, functional similarities and future proposals. Verify market comparisons against official current pages, including free alternatives; separate the price of the package from model subscriptions, integrations and the right to distribute it. Keep missing distribution approval separate from document preparation: flag it before handoff, but do not invent a license, publish the package or block authorized drafting unnecessarily. Keep the owner's private paths, records and settings out of recipient-facing examples.
   - When an onboarding deck and a social carousel are commissioned together, build them from one checked claim map but write for their different jobs: onboarding gets prerequisites, setup and observable first success; the carousel gets one compact idea per slide and a clear next action within the requested slide count. Do not shrink the entire manual into unreadable social cards.
   - Keep complete inventories of mechanics, frameworks, cognitive effects and citations in an appendix; visible slides retain only the explanation needed to understand the action. Distinguish cognitive biases from broader psychological effects. Describe gamification and simplification through real product behavior, not invented points, streak penalties or childish rewards. Perform a second pass against the owner's full correction list so a polished story does not omit mission, setup or a requested companion format.
   - For scientific benefit copy, load `research` and follow its empirical-claim procedure before approving the claim; keep the detailed evidence recipe with that skill rather than duplicating it here.
   - Bound review of existing researched copy by its actual public claims and commissioned completeness checks. Give the reviewer the exact revision, full owner correction and existing claim map; independently open the primary sources needed for consequential promises, rather than automatically rebuilding the literature or market survey. Split responsibility before parallel work: the reviewer judges claims and coverage; the coordinator checks integration, links and delivery. Reopen additional sources only for a concrete inconsistency, missing basis or changed claim, because duplicate checking can delay the requested result without increasing its coverage.
5. **Integrate a clean, reviewable text artifact.** Respect any owner-assigned split between author, reviewer and formatter. A formatting-only role must not introduce new promises, research or substantive rewrites; return a content defect to the authorized author. Separate public page/slide text from editor notes, claim IDs and illustration instructions. Preserve the prior significant draft and keep one current reading copy. After formatting, extract complete public blocks using the next block or section boundary and require equality with each complete reviewed counterpart after only explicitly permitted presentation changes, such as removing a duplicated heading marker. Check titles, unique IDs, order, block count and the complete caption separately. Finding each source passage as a substring is insufficient: extra text can remain inside the output block even when every original sentence is present. Do not normalize away punctuation, negation or qualifications to obtain a match; counts and file existence alone cannot detect a changed promise or omitted paragraph. Check the final artifact's links and language, then deliver the usable texts and recommendation, with appendices separate. Do not describe a prepared comparison script or a pending reviewer as a completed check.
6. **After concept approval, build and verify the agreed artifact.** Expand the approved texts into readable slides; check package consistency and the navigation/copy controls as well as rendering. Keep proposed colors and layouts local to this deck until accepted; a recommendation is not a standing user preference.

For slide decks, use a fixed-size canvas and scale it to fit the viewport.

Default slide size: 1920×1080, 16:9.

Requirements:

- keyboard navigation
- visible slide count
- localStorage persistence for current slide
- print-friendly layout when practical
- screen labels or stable IDs for important slides
- no speaker notes unless the user explicitly asks

Do not hand-wave a deck as markdown bullets. Create a designed artifact if asked for a deck.

Use 1–2 background colors max unless the brand system requires more.

Keep slides sparse. If a slide feels empty, solve it with layout, rhythm, scale, or imagery placeholders, not filler text.

## Prototype Rules

For interactive prototypes:

- make the primary path clickable
- include key states: default, hover/focus, loading, empty, error, success where relevant
- expose variations with in-page controls when useful
- Do not hide dependency installation, external data transfer, or execution permission inside a design-choice button. Ask for the protected action separately, or make every granted action visible in the button label and accompanying text; choosing a layout is not consent to unrelated operations.
- keep controls out of the final composition unless they are intentionally part of the prototype
- persist important state in localStorage when refresh continuity matters

If the prototype is meant to model a product flow, design the flow, not just the first screen.

## Variation Rules

For an open comparison, usually prepare three meaningfully different options, unless the user specifies another number; do not treat three as a minimum that invites unlimited exploration:

1. **Conservative** — closest to existing patterns / lowest risk
2. **Strong-fit** — best interpretation of the brief
3. **Divergent** — more novel, useful for discovering taste boundaries

Compare the same representative screen or route with the same content and available actions in every option. Otherwise differences in features or copy can be mistaken for a preference about visual design.

Variations can explore:

- layout
- hierarchy
- type scale
- density
- color posture
- surface treatment
- motion
- interaction model
- copy structure
- component shape

Do not create variations that are merely color swaps unless color is the actual question.

When the user picks a direction, consolidate. Do not leave the project as a pile of options forever.

## Tweakable Designs in CLI/API Mode

The hosted Claude Design edit-mode toolbar does not exist here.

Still preserve the idea: when useful, add in-page controls called `Tweaks`.

A good `Tweaks` panel can control:

- theme mode
- layout variant
- density
- accent color
- type scale
- motion on/off
- copy variant
- component variant

Keep it small and unobtrusive. The design should look final when tweaks are hidden.

Persist tweak values with localStorage when helpful.

## Content Discipline

Do not add filler content.

Every element must earn its place.

Avoid:

- fake metrics
- decorative stats
- generic feature grids
- unnecessary icons
- placeholder testimonials
- AI-generated fluff sections
- invented content that changes strategy or claims

If additional sections, pages, copy, or claims would improve the artifact, ask before adding them.

When copy is necessary but not final, mark it as draft or placeholder.

## Anti-Slop Rules

Avoid common AI design sludge:

- aggressive gradient backgrounds
- glassmorphism by default
- emoji unless the brand uses them
- generic SaaS cards with icons everywhere
- left-border accent callout cards
- fake dashboards filled with arbitrary numbers
- stock-photo hero sections
- oversized rounded rectangles as a substitute for hierarchy
- rainbow palettes
- vague labels like “Insights,” “Growth,” “Scale,” “Optimize” without content
- decorative SVG illustrations pretending to be product imagery

Minimal is not automatically good. Dense is not automatically cluttered. Choose intentionally.

## Slop Diagnostic: Score Before You Fix

AI design slop has a tiny, predictable failure distribution — designers asked to label AI UIs collapse the "this is AI" signal down to about ten tells. Before polishing or repairing an artifact, run this as an explicit self-audit and write a short report. **Diagnose first, treat second** — auditing and fixing in one breath fails, because the model's prior outweighs the instruction and it repeats the mistake (recolors when it needed re-layout, polishes type on a composition problem).

The ten tells (presence of each = one point of slop; lower is better):

1. **Tech gradient** — blue/violet/indigo glossy gradient on everything.
2. **Generic tech hue** — the default accent is indigo/violet (not chosen for the brand, just the model's favorite).
3. **Feature-tile grid** — icon + heading + sentence × 3, all equal weight, nothing prioritized.
4. **Accent rail** — a colored left strip on cards: decoration pretending to be organization.
5. **Unearned blur** — glassmorphism with no real depth/elevation system behind it.
6. **Monument stat** — oversized numbers filling space that should carry product story.
7. **Icon topper** — a rounded-square icon centered above every heading (Tailwind-template filler).
8. **Center stack** — everything centered because no real composition was committed to.
9. **Default type** — Inter (or system-ui) used by default rather than chosen.
10. **Wrong surface** — the composition doesn't match the surface (e.g. a hero on a Monitor surface). This is the root cause behind most of the others.

How to run it:

- Score the artifact out of 10 (10 = maximum slop). State the score and list which tells fired, in one short report.
- Treat the report as **context, not a to-do list** — it tells you *where* to spend repair effort, it does not dictate edits.
- Then repair, matched to the diagnosis:
  - tells 3, 8, 10 → **re-layout / re-compose** (revisit the surface choice — do not recolor).
  - tells 1, 2, 9 → **recolor / re-typeset** (palette and type are genuinely the problem here).
  - tells 4, 5, 6, 7 → **remove the decoration**; replace it with real hierarchy (scale, weight, spacing).
- Re-score after repairing. Do not declare done while compositional tells (3, 8, 10) are still firing — those are causes, the rest are usually symptoms.

The point of separating diagnosis from treatment: let the audit complain first, then fix only what it complained about, in the register the complaint calls for.

## Typography

Use the existing type system if one exists.

If not, choose type deliberately based on the artifact:

- editorial: serif or humanist headline with restrained sans body
- software/productivity: precise sans with strong numeric treatment
- luxury/minimal: fewer weights, more spacing discipline
- technical: mono accents only, not mono everywhere
- deck: large, clear, high contrast

Avoid overused defaults when a stronger choice is appropriate.

If using web fonts, keep the number of families and weights low.

Use type as hierarchy before adding boxes, icons, or color.

## Color

Use brand/design-system colors first.

If no palette exists:

- define a small system
- include neutrals, surface, ink, muted text, border, accent, danger/success if needed
- use one primary accent unless the assignment calls for a broader palette
- prefer oklch for harmonious invented palettes when browser support is acceptable
- check contrast for important text and controls

Do not invent lots of colors from scratch.

## Layout and Composition

Design with rhythm:

- scale
- whitespace
- density
- alignment
- repetition
- contrast
- interruption

Avoid making every section the same card grid.

For product UIs, prioritize speed of comprehension over decoration.

For marketing surfaces, make one idea land per section.

For dashboards, avoid “data slop.” Only show data that helps the user decide or act.

## Motion

Use motion as discipline, not theater.

Good motion:

- clarifies state changes
- reduces anxiety during loading
- shows continuity between surfaces
- gives controls tactility
- stays subtle

Bad motion:

- loops without purpose
- delays the user
- calls attention to itself
- hides poor hierarchy

Respect `prefers-reduced-motion` for non-trivial animation.

## Images and Icons

Use real supplied imagery when available.

If an asset is missing:

- use a clean placeholder
- use typography, layout, or abstract texture instead
- ask for real material when fidelity matters

Do not draw elaborate fake SVG illustrations unless the assignment is explicitly illustration work.

Avoid iconography unless it improves scanning or matches the design system.

## Source-Code Fidelity

When recreating or extending a UI from a repo:

1. inspect the repo tree
2. identify the actual UI source files
3. read theme/token/global style/component files
4. lift exact values where appropriate
5. match spacing, radii, shadows, copy tone, density, and interaction patterns
6. only then design or modify

Do not build from memory when source files are available.

For GitHub URLs, parse owner/repo/ref/path correctly and inspect the relevant files before designing.

## Reading Documents and Assets

Read Markdown, HTML, CSS, JS, TS, JSX, TSX, JSON, SVG, and plain text directly when available.

For DOCX/PPTX/PDF, use available local extraction tools if present. If not available, ask the user to provide exported text/images or use another available tool path.

For sketches, prioritize thumbnails or screenshots over raw drawing JSON unless the JSON is the only usable source.

## Copyright and Reference Models

Do not recreate a company's distinctive UI, proprietary command structure, branded screens, or exact visual identity unless the user clearly has rights to that source.

It is acceptable to extract general design principles:

- density without clutter
- command-first interaction
- monochrome with one accent
- editorial hierarchy
- clear empty states
- strong keyboard affordances

It is not acceptable to clone proprietary layouts, copy exact branded surfaces, or reproduce copyrighted content.

When using references, transform posture and principles into an original design.

## Verification

Before final response, verify as much as the environment allows.

Minimum:

- file exists at the stated path
- HTML is saved completely
- obvious syntax issues are checked

Better:

- open in a browser tool and check console errors
- Inspect the primary viewport and every additional viewport you intend to report as visually checked. When the screenshot helper reuses its output filename, use one browser call per viewport: set the dimensions, return `print(capture_screenshot())`, inspect the attached image, then switch dimensions in the next call. Batch DOM measurements separately if useful; multiple capture calls returning the same path can expose only the last image, so they do not prove that all screenshots were seen.
- test key interactions
- test light/dark or variants if present
- test responsive breakpoints if relevant; constrain grid children with `min-width:0` and single-column tracks with `minmax(0,1fr)`, and contain a wide diagram, table or nowrap navigation in its own scrolling wrapper. Test document width after expanding the wide content, not only while it is collapsed.
- Inspect the narrow viewport's first screen, not only horizontal overflow: a long table of contents can push every useful conclusion below the fold. Use short navigation labels and a compact menu or contained scrolling navigation while retaining full section headings.
- For answer forms, test draft persistence across reload, empty submission, exactly one queue call per explicit submit, and a readable copy-to-chat fallback without the host bridge. A mocked queue proves the artifact's handler, not delivery to the real review service.
- After the last layout or text correction, rerun only the affected checks on the delivered file within the authorized scope. For a generated presentation, patch its canonical source, rebuild, and inspect the changed output; for a byte-preserving edit to standalone HTML, reload the edited file instead of regenerating it. Keep independent verdicts and manifests attached to their inspected revisions. Hash equality can preserve evidence for unchanged images, but does not verify changed prose or its layout. Do not silently replace old manifest hashes or apply an earlier PASS to new bytes; record the correction and its actual self-check or independent reread. If new rendering or review is excluded, state that boundary instead of starting another full cycle. The targeted bundle-check recipe is in `references/visual-review-workflow.md`.

If verification is limited by environment, say exactly what was and was not verified.

Never say “done” if the file was not actually written.

## Offline HTML verification when browser tools are unavailable

- Prefer an already installed Electron runtime over installing a new browser solely for a local document. Discover the actual executable first; a packaged Hermes app is not interchangeable with a standalone Electron runtime.
- Run a small isolated renderer with a fresh, uniquely named scratch `userData` for every independent test run, `BrowserWindow({show:false})`, `nodeIntegration:false`, `contextIsolation:true`, and `sandbox:true`. Keep that profile only across reloads inside the persistence test; reusing it across runs can turn a successful import into an apparent failure caused by an existing draft conflict. Load only the requested local HTML. Never relaunch or terminate the user's app to obtain a debugging port.
- Block external HTTP requests for an offline artifact; collect console errors, missing anchors and duplicate IDs. Measure desktop and mobile document width instead of assuming responsive CSS works.
- Check real SVG text bounding boxes against their individual cells, not just the outer SVG. Text can overlap neighbouring cells while staying inside the diagram. Wrap long captions and rerun the renderer after correction.
- Keep a sequential isolated Electron renderer alive between documents: register `app.on('window-all-closed', () => {})` before destroying hidden windows, then call `app.quit()` only after all artifact writes finish. Without a listener, closing the last window quits the process even if the next document is about to load; exit zero alone does not establish a complete export.
- After programmatic scrolling, await compositor paint before `capturePage`. Two `requestAnimationFrame` callbacks alone can still leave pixels from the previous page in a hidden window. Inspect the contact sheet, not just DOM IDs and zero overflow. If stale-page captures persist, capture each target in its own fresh hidden viewport, keeping the original inner page dimensions/styles and hiding only the other pages and toolbar; wait for fonts and paint before capture. Record this as a correction to images, not proof of a changed PDF. Save distinct image paths and inspect the first, a middle and the last target plus the contact sheet; unique hashes alone do not prove the right page was captured.
- Capture and inspect the primary viewport and important diagrams. Shut down only the isolated renderer. Record failed attempts separately; an earlier browser timeout must not be overwritten as a success. Renderer success does not prove the recipient opened the file.

## Final Response Format

Keep final responses short.

Include:

- artifact path
- what it contains
- verification status
- next suggested action, if useful

Example:

```text
Created: /path/to/Prototype.html
It includes 3 layout variants, a Tweaks panel for density/theme, and responsive behavior.
Verified: file exists and opened cleanly in browser, no console errors.
Next: pick the strongest direction and I’ll tighten copy + motion.
```

## Portable Opening Prompt Pattern

When adapting a Claude Design style request into CLI/API mode, use this mental translation:

```text
You are running in CLI/API mode, not hosted Claude Design. Ignore references to hosted-only tools or preview panes. Produce complete local design artifacts, usually self-contained HTML with embedded CSS/JS, and verify with available local tools before returning. Preserve the design process: gather context, define the system, produce options, avoid filler, and meet a high visual bar.
```

## Pitfalls

- Do not paste hosted tool schemas into a skill. They cause fake tool calls.
- Do not point the skill at a giant external prompt as required runtime context. That creates drift.
- Do not strip the design doctrine while removing tool plumbing.
- Do not over-ask when the user already gave enough direction.
- Do not under-ask for high-fidelity work with no brand context.
- Do not produce generic SaaS layouts and call them designed.
- Do not claim browser verification unless it actually happened.

## Portable environment and optional dependencies

This is the adapted local instruction set, not a claim of an official hosted Claude Design integration. Preserve the author and MIT license declaration above. `references/visual-review-workflow.md` is included. Resolve the actual project, permitted scratch location, available browser/runtime and tools in the receiving environment; never assume the author's machine layout. `session_search` / `session-mining`, image viewers, browser tools, Electron, `content-delivery`, `research`, `popular-web-designs`, and `design-md` are external capabilities or optional companion skills, not bundled executables. Use them only when present, applicable and authorized. If an optional companion is absent, use the available equivalent for its stated purpose or disclose the precise gap; do not fabricate tool calls or install dependencies automatically. Lavish AXI is optional and not bundled; its commands in the reference apply only after its installed entry and help have been confirmed. No design choice authorizes installation, publication, rendering or testing excluded by the current request. Project coordination, when requested, uses the external public `project-orchestrator` skill, not a private operator/intake split.
