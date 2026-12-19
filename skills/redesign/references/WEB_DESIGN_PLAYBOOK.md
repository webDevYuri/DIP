# Web design playbook

## CORE — Read first

Implement and verify the requested change unless the task is advice or review only.

CORE, “must” and applicable standards are binding. Design choices are defaults. “May” indicates options. Bracketed IDs trace evidence in SOURCES. Works offline.

1. **Resolve conflicts in order.** Explicit developer requirements and scope → applicable accessibility, usability, safety and functionality → user needs and product objectives → established identity and technical constraints → relevant evidence → owner preferences → trends and experiments. Safety, accessibility obligations, truthful state and essential functionality are non-negotiable. Flag irreconcilable conflicts and complete unaffected work.
2. **Discover before choosing.** Inspect the target, current render if available and nearest working analogue. Follow only relevant docs, routes, layouts, styles, tokens, fonts, assets, dependencies and tests. Trace roles, permissions, API or schema when behavior depends on them.
3. **Before design**, infer product, industry, position, audience, fluency, frequency, stakes, page purpose, user and business goals, ranked facts and actions, brand, assets, constraints, states, access and mobile needs. Separate evidence from assumptions. Inherit context for small changes. Derive new identities from the concept. Preserve existing identity unless redesign is authorized.
4. **Act independently.** Choose one direction, layout, type, imagery, components, copy, states, motion and responsive behavior. Break ties by task fit, then reversibility. Fill gaps with reversible local defaults, labeled examples or asset-independent layouts. Never invent capabilities, prices, endorsements, statistics, credentials or business rules. Ask only for indispensable missing decisions, substantial irreversible consequences, unresolved blockers or required permission. Never pause for aesthetic choices or routine approvals.
5. **Stay in bounds.** Choose the simplest change that meets the brief. Edit only the target and essential support. Preserve business logic, data contracts, authentication and authorization. Prefer native features and existing dependencies. Keep presentation changes local. No unrelated refactors, destructive actions, installations, paid services, external disclosure or deployment without authorization. Research only material gaps unresolved locally.
6. **Build through completion.** Require semantic controls, names, keyboard operation, visible unobscured focus, readable contrast, reflow and accessible feedback. Target WCAG 2.2 AA unless stronger rules apply [W]. Drive UI from actual state, including failures. Implement, render, exercise, diagnose, repair and retest using CHECK. Compilation proves no visual claim. Stop when material issues are resolved and gains become marginal. Briefly report outcome, checks, assumptions and gaps.

**Owner preference.** Prefer distinctive composition, readable type, intentional space, fine detail and interruptible motion. Restraint must preserve personality and useful information.

## MAP — Selective reading

Start with CORE + MAP, finish with CHECK. Only range reads save input tokens. With full input still filter by task.

- Page/product → BRIEF, ART, TYPE, BUILD, ACCESS, CRITIQUE and relevant sector. Add PAGE for public pages, LOOK for identity, SYSTEM for new styles. Load changed interactions below, including STATE + SIGNAL for remote data or submissions.
- Sector → TRAVEL (places), TRADE (sales, giving), SERVICE (tasks, finance, health, learning), MEDIA (publishing, creative, social).
- Local fix → host context + affected topics only. Composition/images → ART. Headers, openings, sequence → PAGE. Fonts → TYPE. Color/tokens/icons → SYSTEM. Visual diagnosis → CRITIQUE.
- Actions/groups → CONTROL. Inputs → FORM. Navigation/overlays/galleries → NAV. Collections, search and tables → FIND. Pricing comparisons → TRADE + FIND. Charts → METRICS.
- Shared state, loading, async, empty states or prototype handoffs → STATE. Toasts/errors/deletion → SIGNAL. Gestures/transitions → MOTION. Storytelling and product walkthroughs → MOTION + STORY. Component boundaries, reflow, locale or performance → BUILD. Accessibility → ACCESS.
- Benchmark comparisons only → BENCH. Evidence audit only → SOURCES.

Read each chosen section up to the next level-two heading.

## BRIEF — Choose direction

Complete one line from evidence [G N6 D8]. “When ___, this user needs ___ before deciding ___, so lead with ___, prove it through ___, and make ___ easy.” Trace entry → decision → action → result → recovery. Cut steps unrelated to comprehension, consent or completion. Predict a testable outcome (correct choice without backtracking). Protect the highest stakes first, then optimize frequent tasks.

| Dominant condition | Direction | Change course when |
|---|---|---|
| Discovery, taste or identity drives choice | Immersive, editorial, spacious. Optional motif or motion | User starts comparing. Align attributes and quiet the backdrop |
| Novice, anxious or infrequent | Familiar structure, plain words, short groups, visible help | Expertise is evident. Expose precise terms and shortcuts |
| Repeated operations | Functional, compact, stable positions, minimal motion | Error cost rises. Isolate review, show consequences |
| Play and exploration are the product | Playful voice, expressive transitions, experiment with presentation | Controls become hard to predict. Restore conventional behavior |
| Sensitive or consequential decision | Calm authority, dated evidence, explicit alternatives | Never borrow urgency, spectacle or rewards to accelerate consent [H15 A10] |

Match evidence to audience and task. Industry alone cannot choose a style.

Share voice, type family, control meanings and focus across surfaces. Vary density and motion. Lead marketing with value, sign-in with access and recovery, transactions with commitment details, customer homes with status and next task, admin with exceptions, settings with task groups and save scope, docs with retrieval.

## LOOK — Derive an identity

1. Find a visible fact in the work, place, material or audience ritual. Set two traits and a boundary (“precise, warm, never clinical”). Complete “Because ___ matters here, repeat ___ in ___ and ___.” No assets? Use the product’s characteristic language, units or input/output structure.
2. Extract one reusable relationship [P1 P3 P4 K1]. A courtyard frames a view → inset photos and room names within wide margins. A poetry archive → verse becomes artwork [B8]. Choose the cue that survives a detail page and mobile crop without changing control behavior.
3. Pick by content. These associations are hypotheses.

| Trait | Through structure or type | Through image, surface or pace |
|---|---|---|
| Precision | Flush columns, distinct figures, ticks at true intervals | Consistent magnification, crisp crops, immediate settling |
| Warmth | Open letterforms, conversational captions near their subjects | Eye-level human details, diffuse light, gently tinted ground |
| Authority | Firm title, source and date on a steady axis | Straight documentary framing, high contrast, stillness |
| Playfulness | Unexpected word scale within predictable rows | Recurring cutout or responsive accent after low-stakes success |
| Sophistication | Deliberate scale jumps with quiet supporting text | Tonal layers, exact crop edges, unhurried changes |
| Energy | Compact headlines, directional alignment | Tight action crops, alternating large and small fields, short beats |
| Exclusivity | Selective inventory, individual captions, quiet navigation | One revealing material detail per view, quiet surrounds. Keep terms visible |

Carry the cue across surfaces, reducing area and motion as work intensifies [V1 K6]. A courtyard frame can reduce to aligned photo margins in room selection and disappear at payment.

## TRAVEL — Stays, reservations and places

For chains and aggregators lead with destination, dates, occupancy and search [B14 B15]. For one property omit destination entry. Pair maps with lists. On return preserve criteria. Compare total stay, location, room fit and cancellation on aligned rows. Recheck price and availability where supported. Show restrictions and require acceptance of changes before commitment.

| Position | Discovery | Move into booking |
|---|---|---|
| Luxury boutique | Architectural restraint → inset wide view, spare sans, mineral tones, exact margins. Or intimate host → candid details, expressive captions on warm paper. Derive from place [K1 P4 L3 L4] | Quiet header with visible rates. Optional dissolve from room to detail. Still rate rows |
| Budget | Compact search band, strong date and total numerals, clear accent against plain ground. Honest room photo beside inclusions [L5 O4] | Keep distance and fees near total. Instant edits over atmospheric sequences |
| Tropical resort | Panoramic color or close human activity. Short title clear of subject, route to villas and transfers [O5] | Keep “Check rates” outside media. Compare access, activities and rooms in still rows |
| Business | Location and arrival times beside map or work amenities, compact labeled links, restrained type [O6] | Flexible terms and repeat booking prominent |

A centered mark can coexist with a separate reservation control [O3]. Restaurants need location, hours, readable menus and party size alongside atmosphere [O20]. Real estate needs buy/rent intent, area, cost and comparable facts before viewing requests [O18].

## TRADE — Evaluation and purchase

- Self-service SaaS, including consumer tools → name audience and outcome. Show input becoming output. Pair conversational type with a readable interface crop or lead with the result. Reuse the product accent. Offer trial if available [O1 L8].
- Enterprise software [O2] → align a precise outcome with annotated workflow, then integrations, verified safeguards, pricing basis and demo. Use compact navigation and quiet diagram surfaces. Keep typography on signed-in screens. Replace the pitch with current work.
- Professional services [N1 O7] → sector paths into dated cases, named expertise, costs where known and contact. Try a publication-like index with confident titles or a documentary project essay. Keep evidence shareable without unnecessary gates.
- Retail [B22 B23 B24 V13] → mass-market grids need consistent image scale, scannable names, clear prices and visible filters. Luxury may isolate one object or pair material details with in-use views [O17 L1]. In both, pair gallery with a stable purchase column. Keep variant, stock, delivery and returns together. On mobile expose selection without traversing the entire gallery. Mark unavailable options, allow deliberate zoom, keep checkout still and guest access obvious where supported. Marketplaces distinguish seller, fulfillment and recourse [O22].
- Local services [O21] → task and coverage first, compare rates, skills and availability, confirm scope before scheduling. Prefer work photos to generic trust seals.
- Nonprofit [O19 B10] → pair documented need and use of funds with dignified imagery and explicit amount and frequency. Keep recurring consent unmistakable.

**Plan choice.** Base the overview, comparison and estimate on the same verified terms. Preserve inputs and filters across views. For long tables offer “Differences only” and a way back to all rows. Show the billing period, included quantity and how extra charges are calculated. Test just below, at and above tier limits. State the basis of a recommendation (seat count, feature needs or both). Carry the chosen plan into signup and check that terms agree.

## SERVICE — Work, money and care

For repeated or sensitive tasks keep navigation stable, reserve color for meaning and motion for immediate feedback.

- Utility [H9] → compact input → answer with units → edit or reset. Align input/output for repeated conversions. Emphasize the result over the title. Public services [H8] add eligibility, cost, preparation, alternate channels and confirmation in familiar linear layouts.
- Developer tool [D21 O10] → searchable versioned reference with task index, short prose and a contrasting code surface. State prerequisites. Pair runnable request with response and recovery. Stack on mobile. Monospace for literals, copy feedback, no staged reveals.
- Operations [O11 C7 K6] → muted sidebar, stable filter strip, aligned exception rows and contextual detail panel. Monitoring may lead with one trend over records. Triage starts with the queue. Keep units, selection and reversible batch tools visible when needed.
- Consumer finance [H6 H15] → isolate amount and recipient, group fees, timing and risk before review. Distinguish pending from settled. Institutional desks use compact tabular figures, units, timestamps and stale-feed warnings. Avoid celebratory trading cues.
- Healthcare [H2 H17] → approved urgency guidance before promotion, direct care paths, plain large labels, distinct alert ground and private forms. Wellness may use gentle progress imagery without clinical promises.
- Learning [H13 H16] → level and effort, resume at next meaningful step. Pair a readable lesson column with a progress outline. Alternate explanation, diagram and practice. Explain what to try next. Allow replay.

## MEDIA — Reading, expression and participation

- Editorial [O9 L12 Z10] → news needs a clear masthead, section routes, unequal headline weights and lead crop. An archive can repeat equal frames with varied artwork. For articles, shift to a still reading column with occasional wide figures. Preserve byline, date, corrections and ad distinction.
- Portfolio or agency [O15 O14 Z5] → dominant project beside quieter studies or a typographic index for deep catalogs. Let work supply color, keep captions and navigation consistent. Identity may lead if the studio’s voice is itself evidence. Explain role, constraint and outcome before inquiry. Keep projects reachable without reveals.
- Entertainment [O12 B9] → key art and title lettering for discovery. Compact genre, platform and price for comparison. User-controlled previews, immediate resume.
- Community [O13 D3] → scannable threads with author, time, context and replies. Subdue counts and surface moderation and audience controls where supported. Buffer new posts above a reader’s position.

## ART — Compose attention

**Block with real content.** Order first fact → evidence → action (amount → fees → review). Urgent exceptions can lead. Front-load distinguishing words [U]. Group content before adding containers. Match DOM to reading order [G10]. Choose by relationship [G17 G7 Z].

| Content relationship | Starting construction | Reflow or reject when |
|---|---|---|
| One continuous argument | Contained column. Align title, body and closing action. Widen figures independently | Long measures dilute focus. Cap prose, keep captions with images |
| Claim and proof | Align tops. Try 2:3 copy to demo, then size by copy wrap and smallest legible detail | Stack claim, legible evidence and decision when either fails. Never shrink an entire UI to fit |
| Lead and satellites | Editorial asymmetry. Span the lead across two tracks beside a narrower stack. Align the next group across both | Finish lead first on mobile. Equal tracks for equal priority |
| Peers or comparisons | Align images, titles and actions via grid or subgrid. Uniform crops for comparison, varied spans for curation | Remove columns when labels crowd. Switch to rows for attribute scanning |
| Place or atmosphere | Full-bleed scene with a common inner text edge. Direct gaze or open space toward copy | Move text onto solid ground if any crop loses contrast. Contain artwork whose edges matter |
| Grid break for emphasis | Let one image cross a gutter or overlap a color field. Hold another edge aligned and reserve space in flow | Remove overlap before collision, zoom clipping or order changes. Avoid on forms and tables |

**Balance.** Give the priority both position and contrast through area, value or isolation. Balance a small dark cluster against a broad pale field. Faces, saturation and movement can compete. Reframe distractors. Leave space ahead of a gaze, close gaps separating claim and proof [V N2].

**Inside components.** Align repeated identity, value and action slots. Start with a local spacing token or fraction of body leading. Keep label/value gaps tighter than peer gaps and task breaks wider. Align text baselines. Check visible icon edges before moving the row. Test a wrapped title and missing metadata [N K6].

**Direct images.** Give permitted assets a job (scale, place, human consequence). Keep light or viewpoint consistent, vary distance from context to detail. Protect subjects across crops. Prefer diagrams for hidden structure, actual output or type over filler [X P R V7 V13]. Make roles recognizable through tools, surroundings and actions. Keep illustrative people and sample outcomes visibly distinct from attributed customer evidence.

## PAGE — Opening to closure

Skip a hero if title plus tool, product or article already orients visitors [K7 Y13]. Aim to show purpose and a next step in the first view before interaction, without squeezing text or hiding terms. Signal continuation with content or a specific link. Avoid false endings from fixed viewport heights [K9].

| Need | Lead with |
|---|---|
| Perform a known task | Functional opening. Title, indispensable constraint, live input and result area |
| Understand a promise | Text-led. Concrete outcome and example. Center a short single message, align longer explanation to the reading edge |
| Believe a complex claim | Product-led. Pair action and consequence. Annotate one detail. Recompose for mobile [L8] |
| Choose by sight | Image-led. Show the distinguishing view beside identity, price or availability. Use immersion only when the scene itself informs choice [L4 L14] |
| Explore competing stories | Editorial. Lead story with byline or context, quieter routes beside it. No competing promotional headline [Z6] |

**Header.** Integrate by sharing background and alignment. Use transparency only if links, focus and mark stay legible over every frame and crop. Otherwise use a solid band [L1 V15]. Keep the key route when collapsing. Pin only frequent actions worth the height. Ensure focused controls and anchor targets remain visible [K10 Q4]. To reduce jitter, try requiring more scroll travel to hide the header than to reveal it. Keep it visible while a menu is open or focus is inside.

**Sequence.** Give each section one unanswered question. Resolve prerequisites before objections. Group interchangeable peers. A first-time buyer may need output → method → limits → trial. A returning buyer may need availability → terms → book. Keep the primary action beside sufficient evidence, offer a quieter path for uncertainty. Repeat only after new reasons to decide [K3]. Name the immediate destination (“Compare plans” before selection, “Start trial” when ready to enroll).

Repeat geometry for like content. When the question changes, vary scale, density or medium while retaining an edge, color or subject. Avoid arbitrary alternation. End with the next useful action. Group support, contact, unresolved routes and required links in the footer. Keep transaction footers compact [G17 Y12].

## TYPE — Fit the language

1. Test actual scripts, punctuation, long labels and I/l/1, O/0 at working size [D18 J1]. Thin strokes that distinguish a display face can disappear in labels. Use robust UI strokes and automatic optical sizing where supported [T6].
2. Start with one family. Pair distinct roles by sharing one quality (letter endings) and contrasting another (narrow display, open reading face). Match perceived lowercase height when adjacent.
3. Build from reading size. Adjust these Latin trials [T T2 Y5] by script, face and task.

| Role | First trial | Adjust by context |
|---|---|---|
| Prose | 1–1.125rem, 1.45–1.7 line height, around 66 characters | Increase leading for longer measures. For articles try a larger introduction, regular text and smaller captions aligned to figures |
| Utility and data | Body near 1rem, secondary text around .875rem, titles 1.25–1.75× body | Emphasize input and result. Dashboards use alignment and medium weight before size. Align decimals and units, use tabular figures, test negatives and live digit changes [T4 T11] |
| Display | Try 2–3× body, 1.05–1.2 line height if marks clear | Isolate a hotel name against quiet space. Limit a SaaS headline so proof and action stay visible |

Use regular for reading, medium for navigation, concentrated bold for priority. Keep captions adjacent. Leave body tracking natural. Open short Latin capitals slightly, tighten display only for visible gaps. Avoid tracking joined scripts.

If a short last line breaks a phrase, adjust width before shrinking type. At narrow widths reduce display contrast in size, keep it in weight. Try `text-wrap: balance` for equivalent short lines, `pretty` to discourage a lone last word while filling the width. Check actual browser results [Y15]. Avoid forced breaks across locales. Test relative sizing with zoom, both themes and blocked webfonts. Match fallback width and x-height, consider `font-size-adjust`, then recheck shifts [J14 T10].

## SYSTEM — Make repetition meaningful

Map raw values → semantic roles → component states (blue-700 → action → button fill) [D H L]. Reuse existing tokens. Promote repeated relationships, keep unique artwork local. Maintain one source for focus, density, radius and state behavior. Test variants in context.

- For task screens start with neutral surfaces. Derive an accent from assets or a defining product material. Without either use one contrasting action hue. Vary lightness for hierarchy and chroma for emphasis. Reserve attention for actions and exceptions. Check local meanings and compare swatches in context [V3]. Pair semantic colors with text or shape. Remap surfaces, ink, links, focus, disabled and chart colors per theme. Test OS preference and saved override. Avoid blanket inversion.
- Separate by spacing first, then a rule or tone. Use elevation for overlap or movable layers. In dark themes distinguish by surface value [Y]. Use gradients to protect legibility or convey material, texture for identity and glass only with controlled backgrounds and opaque fallback. Remove stacked shadows and repeated pill shapes when they imply false interactivity.
- One icon family and optical weight [I]. Match stroke and visible size to adjacent text, center optically, enlarge hit area independently. Label unfamiliar actions visibly. Reserve symbolic marks for meanings users can distinguish here [V2]. Hide decorative SVGs from assistive technology. Mirror directional actions where meaning reverses.

## CONTROL — Select by behavior

| Need | Default and boundary |
|---|---|
| Navigate or act | Link with real destination for navigation. Button with explicit type for commands. Verb + object near affected content. One strongest action per decision group, comparable prominence for neutral choices. No redundant “Learn more” beside a clear linked heading |
| Communicate interaction | Distinguish hover, keyboard focus, press, busy, persistent selection and disabled. Keep sizes stable. Hover only actionable targets. Explain unmet prerequisites nearby. Native disabled removes tab access. If using aria-disabled, block activation too [N4 S11] |
| Choose | Radios to choose one of several visible options, checkboxes for independent selections, select for longer familiar sets. Switch for immediate on/off. Stable toggle label with pressed state for a mode [Q10 Q11] |
| Qualify | Plain metadata by default. Badge for relevant count or exceptional status, tag for category, button chip for removable filters with specific accessible name. Remove button chrome from passive labels [C2 C3] |
| Group | Card for one independent destination with related evidence. Use list for repeated scanning, section for connected narrative, table for comparison. Avoid nested cards and interactive descendants of links [C1] |

## FORM — Reduce effort without hiding cost

Ask only necessary questions in dependency order. Use a single column, persistent labels, fieldsets and legends, optionality, format hints, correct input mode and autocomplete. Allow paste, password managers and accessible authentication alternatives. Reuse earlier answers within a process unless invalid, essential to repeat or security-sensitive [F13 F16 Q16].

Group familiar fields. Split complex decisions into logical steps with current step, truthful progress, back and editable review. Avoid one page per trivial field [N8 B21 C10 D22]. Validate the active step before advancing and the full submission at completion. Focus the new step heading, scrolling only if needed. Preserve safe answers on Back. Clear sensitive fields when switching sign-in contexts.

Validate complete values on blur or submit, then clear errors as corrected. Identify field, problem and repair (“Enter a date after 6 May”). Associate hints and errors programmatically, mark invalid, focus a linked summary for multiple errors or the single invalid field [S5 F14]. Keep server failures separate.

## NAV — Preserve place

- Header for global destinations, sidebar for frequent cross-section work, breadcrumbs for deep ancestry. Mark current page. On client-side navigation update title and orient focus to new content. When links stop fitting, keep key action and use labeled menu disclosure with expanded state, ordinary links and Escape to close and restore focus. Avoid application menu roles for site links [C15 D24].
- In a feature menu, pair unfamiliar names with a benefit or product preview. Match previews on hover and focus. Allow pointer travel into the panel. Give linked previews the same destination as their row. Let tall menus scroll within the available height.
- Tabs switch peer views. Arrow between tabs, activate manually with Enter/Space if loading incurs latency. For comparison show both. Accordion or native details for independently optional sections. Keep required content open [C5 C6 C13]. Show short answers together for scanning. Disclose longer help procedures by task.
- For shareable views, restore selection from the URL on direct entry and history navigation. Drive the active label, imagery, details and destination from that selection. When switching views in place, keep focus on the activating control.
- Tooltip only for short supplementary descriptions on focus and hover. Make dismissible, hoverable and persistent while needed. Put actionable content in a labeled popover with keyboard dismissal. Command menus need arrow navigation, activation and Escape [N11 D15 Q5].
- Inline drawer for editing alongside context. Overlay drawer or bottom sheet on narrow screens if needed. Modal only for a blocking decision. Prefer named native dialog with showModal, inert background, sensible initial focus, contained Tab cycle, visible close, Escape and return to invoker or logical successor. Use a page for extended tasks [C16 A D13].
- Timeline for dated events, stepper for ordered tasks. Prefer visible choices to a carousel. If sequential media warrants one, expose position and previous/next controls. Default paused, stop rotation on focus or hover, require explicit restart [C14]. Loop only where order is optional. Limit visible items to preserve legibility. Bring focused items into view. Keep captions and actions clear throughout a drag. Preserve vertical scrolling through horizontal galleries.

## FIND — Locate and compare

When changing collection behavior, identify what repeats on each input or render. A direct scan suits a small bounded list. For repeated lookups, consider a set or map built once per data change. Account for memory, key equality, duplicates and order. For frequent filtering, compare scan time, rendering cost and request frequency at realistic sizes. Memoize only with a clear benefit and invalidation rule. Use remote filtering only when the authorized data contract supports it.

- Search for known terms, facets to narrow, categories to explore. Preserve editable query, result count and active filters even when controls collapse [D20 B23]. Include distinctive attributes in results. Show relevant facets, allow alternatives within a facet where meaningful, remove individually or reset all.
- Offer a short combobox list for likely completions. Distinguish categories. Arrows highlight, Enter selects, Escape closes. Allow direct submission. Ignore obsolete responses [B20 C12].
- List for independent summaries. Table for repeated attributes. Use caption, scoped headers, aligned units and numeric columns, header sort buttons and aria-sort on the sorted header. Show selection count, batch scope and failures. Compare products on identical rows [C7 Q7 N5].
- Narrow screens retain identity and decision columns, reveal secondary details or locally scroll a labeled, keyboard-accessible table. Sort and filter the full dataset before paging. Reset page on criteria change. Prefer pagination for returnable positions, load-more for browsing. Restore filters, page, item and scroll on Back [Q13 N9]. Virtualize only after measuring and testing focus, reading order and findability.

## METRICS — Support a decision

State the question and what action follows. Lead with exception or trend, then comparison, then underlying records. Give values units, denominator, time range, source, freshness and meaningful baseline. Distinguish zero, unknown and missing intervals.

Use zero-based bars for category magnitude, lines for ordered time, scatter for association, table for exact lookup [C9 D17]. Label series directly, supplement color with shape or pattern. Provide a takeaway and accessible values. Make interactive details available by keyboard and touch. Avoid dual axes or truncation that change the apparent conclusion.

## STATE — Render the truth

Give each fact one owner. Keep interaction state local until other consumers need it. Derive filtered rows, counts and flags from authoritative data and current inputs. Keep drafts distinct from committed values. Define when subscriptions, timers and pending requests end.

Per resource derive display from request ID, confirmed data, freshness, pending edits and error. Never infer empty from missing or success from time.

| Actual condition | Render and recovery |
|---|---|
| First confirmed empty | Explain what belongs here. Offer one allowed start action or explain who supplies data. Teach a short prerequisite only if necessary. Illustration may orient. Routine cleared queue needs a sentence |
| Zero matches | Echo criteria. Offer edit, remove filters or reset. Keep input. Offer creation only for genuine first use [S1] |
| Initial fetch | Render independent content first. Reserve known geometry with static skeletons hidden from assistive tech. Otherwise use a labeled local spinner. Announce loading once. Avoid flashing loaders, habitual shimmer and artificial minimum waits [S2 S10] |
| Long operation | Show confirmed stages or measured completed/total via labeled progress. Unknown total → indeterminate. Offer cancel, leave or resume only if supported. Surface stalled or failed status from actual events [S12] |
| Refresh or offline | Retain still-authorized data for the same context, flag stale values with timestamp when freshness matters. Prevent unsafe actions. Distinguish local draft, queued and synced. Never promise automatic retry without one |
| Failure or partial result | Preserve successful items and safe input. Name affected subset and retry only failed work when safe. Show unavailable with explanation, sign-in or access path as appropriate. Never leak protected details |

For reads, abort superseded requests where possible. Guard success, error and cleanup against stale IDs. Check HTTP and business outcome [S8]. For writes, prevent duplicate submission per intent. Treat accepted jobs as pending. Timeout after dispatch can mean unknown outcome. Check authoritative status before retry. If unknown, show pending verification and a safe follow-up path. Reuse an idempotency key only under the API contract [S9].

Optimistically apply only cheap reversible changes. Mark pending, track each patch and version. On rejection remove that patch without clobbering later edits, refetch and explain. Serialize conflicting edits if ordering cannot be reconciled [S7].

**Prototype boundaries.** Label simulated forms before entry and request fictional details. Report the actual result (“Draft ready” for a local draft). Flag live actions inside previews before activation. For provider-hosted booking, offer a direct link if the embed fails and rely on the provider for availability and confirmation.

## SIGNAL — Match reach and urgency

Choose by reach, persistence and action [S3 S4 S6 S13].

- Obvious confirmed change → skip extra notification. Consequential completion → durable receipt, reference if available and next steps [D23].
- Field, row or operation needs repair → persistent adjacent message until resolved. Say what failed, what was retained and how to recover. Widespread outage → banner near page start plus local impact. Blocking choice → dialog.
- Incidental update outside current focus with durable equivalent → toast at a consistent edge clear of controls and keyboards. Start around seven seconds for a short passive message [S3]. Pause on hover/focus, allow dismissal, deduplicate and queue or summarize bursts. Never time away the only error, action or undo. Keep important messages retrievable.
- Expose status without moving focus via a pre-existing `role="status"` region. Reserve `role="alert"` for urgent interruptions. Announce meaningful transitions once, avoid every percentage tick. Never rely on color alone.

Prefer real undo for reversible mistakes. For high-impact deletion, name object, count and consequence, separate initiation from final explicit confirmation and focus the safe choice. Check authority again through existing service. For covered legal, financial and data submissions meet WCAG 3.3.4 through reversal, checking with correction, or review with correction and confirmation [F15 S11].

## MOTION — Explain a change

Omit motion without a task or story benefit. Timing ranges adapt system examples [M1 M3 M10]. Distances are judgment defaults. Commit state and enable interaction independently of animation.

| Trigger and job | Starting treatment | Omit or adapt |
|---|---|---|
| Hover, press, selection, toggle | Immediate focus and press. Color or small indicator shift, 70–150 ms ease-out | Instant for repeated work. Avoid target movement |
| Open, close, disclose | Fade with 4–8 CSS px travel from trigger, 150–240 ms ease-out. Shorter ease-in exit | At close, restore focus if inside and immediately make the panel inert. Avoid animating long text height |
| Reorder, panel or shared detail | Move surviving items from prior to final bounds with transforms, 200–400 ms ease-in-out. Preserve identity and reverse direction on return | Skip for unrelated routes, rapid filtering or unstable matches. Feature-detect View Transitions [M5] |
| Direct manipulation | Track pointer without easing. On release settle to destination, optionally damped spring with little overshoot | Avoid bounce for precise or consequential work |
| Story or reveal | Optional short stagger within one transition budget. Tie scroll progress to an explanatory illustration [M7] | No scroll capture, hidden initial content, delayed controls or repeated list cascades |

Use CSS transitions for local changes. Reverse or retarget from current presentation on interruption. Cancel old callbacks, latest intent wins [M11]. Prefer opacity and transform. Profile layout, paint and dropped frames [M4]. If swapping short panels causes a jump, transition from the currently rendered height to the incoming panel’s natural height, then release the constraint. Across related routes, hold the shared layout steady and transition only changed content. Keep the previous decorative image until its replacement is ready.

Under `prefers-reduced-motion: reduce` in CSS and script, drop travel, zoom, springs, parallax, auto-reveals and shimmer. Retain state cues [M6]. Supply tap and keyboard alternatives to drag, swipe and pinch (move buttons, previous/next, zoom). Keep native scrolling and zoom. Activate on release with cancellation [M8 Q1 Q2].

## STORY — Choreograph a public sequence

Use with MOTION for transformation, continuity or atmosphere. Skip for repeat work, urgency or poor performance. Start with a complete static frame. Name one change to follow [K13 Z28 M25].

- **One timeline.** Sketch start and finish per element [J11]. Keep header, copy and action usable immediately. Try a 320 ms ease-out for the image, starting a 200 ms accent at 60 ms. Overlap related beats. Stagger only to convey order. Shorten offsets or move together if the last item lags.
- **Type and masks.** Move a whole short phrase a fraction of a line within generous bounds. Preserve semantic text and natural reflow. For a coordinated image reveal animate `clip-path` between inset shapes on reserved media along the same axis. Never clip controls or hide indispensable proof. Check accents, crop and paint cost [M23].
- **Product walkthrough.** Show how one choice affects later steps in the same example. In an order demo, the delivery date changes the schedule and the selected price appears on the invoice. Distinguish simulated gestures from working controls. Let users advance, revisit and replay ordered steps without wrapping at the ends. Derive copy, progress and product state from the current step. Show each result directly under reduced motion.
- **Scroll story.** Map each section to one change in a supporting figure. Establish the scene, isolate a detail, then show its consequence. Keep native scrolling. Use a scroll timeline on a sticky figure within its section while it fits, else inline stills [Y8 M20]. If every step matters, offer direct controls. Preserve the current step when switching layouts and remove extra scroll travel in manual mode. Optional parallax moves background detail slightly slower than the subject. Remove if text drifts, edges show or tracking becomes difficult.
- **Continuity.** Keep header steady. Share a unique `view-transition-name` between thumbnail and detail. Move matching content only. Let neighbors settle together. Skip on rapid Back, browser-provided transitions or changed identity [M22 M31].

Feature-detect enhancements. Cancel on new intent. Reduced motion, missing APIs or failed assets must leave the complete message and action immediately accessible [M32].

## ACCESS — Minimum checks

Use applicable WCAG 2.2 A/AA criteria [W]. These checks are a subset.

- Document language and title, meaningful landmarks and heading order, bypass repeated navigation. Give controls accessible names containing visible labels, correct role, state and value. Describe images by purpose, empty alt for decoration, text equivalent for complex figures. Supply applicable captions and audio description.
- Text contrast ≥4.5:1, large text (18pt or 14pt bold and up) ≥3:1. Required control and graphical cues ≥3:1 against adjacent colors. Check actual composites and every state. Exceptions include inactive controls, keep them legible anyway [D14 Q8].
- Target ≥24×24 CSS px unless a defined exception applies (e.g. qualifying spacing or inline text). Prefer generous touch areas. Keyboard through all tasks without traps. AA prohibits entirely obscured focus, aim for fully visible [M9 Q4].
- Test 200% text resize and 320 CSS px reflow for vertical scrolling. Isolate necessary two-dimensional content. Override applicable spacing together to 1.5 line height, 2em after paragraphs, .12em tracking and .16em word spacing. No lost function or text.
- Avoid flashing. Provide pause, stop or hide for nonessential parallel auto-motion over five seconds and control concurrent auto-updates. Let users turn off, adjust or extend applicable time limits. Disabling nonessential interaction motion is AAA and a playbook default [D16 S13 Q3].

## BUILD — Adapt to content

**Component decisions.** Trace the primary action and keep behavior that changes together in one place. Compose existing controls when their semantics, focus and event behavior fit. Extract a component for a distinct responsibility, lifecycle or shared rule. Keep simple variations local. For a costly decision, compare the direct approach with the strongest alternative on behavior, accessibility, rendering cost and upkeep. Prefer named steps and explicit branches over clever one-liners that hide ordering, early returns or effects.

Start with logical narrow DOM order. Grow until another column earns its space. Break at content failure. Use Grid for shared tracks, Flex for wrapping groups, container queries for reusable regions. Let content and grid tracks shrink without clipping controls. Wrap long identifiers. Bound fluid headings with relative units and test zoom [F4 F5 Q14].

Budget height as well as width for headers, heroes and product previews. Let content outgrow a viewport minimum. Fit previews to their actual frame by removing secondary detail before shrinking key text or targets.

Set lang and dir. Use logical properties and bdi for mixed-direction strings. Format units, dates, plurals and currency by locale. Test long translations, RTL, font substitution and missing assets [F6 F7 Q15].

Reserve image dimensions, use srcset/sizes for resolution and picture for alternate crops. Avoid lazy loading the likely largest initial element. Defer secondary media and yield between costly tasks [P F2 F3 F11]. Field targets at the 75th percentile separately for mobile and desktop [F1] are LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1. Use lab runs for diagnosis only.

For optional motion clips, lead with a still, load near the viewport and pause offscreen or in hidden tabs. Keep the still when playback fails, data saving is requested or motion is reduced.

## CHECK — Prove and refine

Component/state → host and transitions. Section → add neighbor rhythm and wrapping. Page → full path and responsive composition. Product → sample each distinct template, role and theme, follow handoffs and return paths. Use authorized test data. Simulate faults only in tests.

When logic changes, compare outcomes, order, focus, errors and side effects with the original behavior or agreed contract. Check the most credible failure. Verify performance claims at representative sizes. Remove unnecessary state or indirection introduced by the change.

1. Inspect available renders and screenshots at matched content, fonts and sizes [A6]. Check focal order, next action, tone, type, crop, alignment, density, icons and consistency. Use CRITIQUE for visual weaknesses. Test narrow, intermediate, wide and around breakpoints with zoom, long labels, blank and extreme values. Include a short laptop viewport at default zoom and mobile forms with the keyboard open.
2. Exercise relevant paths with keyboard, pointer and touch. Test hover, press, focus return, overlays, validation, disabled and selected states, direct links, Back, empty results, slow, failed, partial and repeated requests, offline, recovery, success, announcements and reduced motion. Interrupt and reverse transitions. Rotate during a step. Inspect sticky sequences live for entry and exit in both directions. Full-page captures can include the entire scroll distance. Check persisted outcome, console and network. Apply ACCESS where affected. Check forced colors. With a screen reader, navigate headings, operate by name and listen for errors and duplicate announcements [F9 A7 A8].
3. Without vision, inspect DOM and accessibility tree, tab sequence and computed type, spacing, focus, contrast and dimensions. Compare scrollWidth to clientWidth. Use getBoundingClientRect for clipping, targets, alignment and overlap. Check intentional scrolling and hit testing [F12]. For flat colors calculate (lighter relative luminance + .05)/(darker + .05). Use a local contrast checker where possible. Never claim visual verification without seeing the render. Without a browser use static and behavior tests, flag rendering unverified.
4. Record defect → user consequence → smallest fix → replay. In order, resolve (1) broken functions, access, safety or truth, (2) task friction and obscured priorities, (3) context or brand mismatch, (4) visible inconsistency. Leave (5) taste alone once coherent. Never average away blockers. Report unresolved material issues as incomplete [A12 N3].

## CRITIQUE — Diagnose a polished but weak render

Compare matched views. At thumbnail size identify the strongest mass. At reading size trace fact → proof → action. At page scale name each block’s purpose. Correct one cause. Keep the edit if it clarifies the intended order or tone without regressions. These prompts cannot identify authorship [N7 A5 B7].

| Visible symptom | Likely cause → correction | Keep the treatment when |
|---|---|---|
| Nothing leads or several elements shout | Equal contrast → mute competing fills, group evidence, isolate the key fact before scaling it | Peers genuinely need comparison |
| Centered slogan floats above work | Missing proof → name the actual result and pair with output, lead story or tool | Short singular premise with adjacent proof |
| Interchangeable feature cards | Hidden relationships → turn dependencies into a worked sequence, differences into aligned rows, related benefits into annotations | Independent destinations [Z10] |
| Eyebrows, pills and nested boxes overpower titles | Redundant grouping → move useful qualifiers beside titles, replace shells with shared edges, gaps or a hairline | Status, real boundaries or independent actions need distinction |
| Predictable or unrelated sections | Mechanical rhythm → preserve an alignment, vary scale at the next decision, connect with a shared subject | Repeated tasks need predictable positions |
| One side feels heavy or the gap feels accidental | Competing crop, dead space or awkward wraps → narrow the louder mass, move the subject inward or reconnect caption and image | Space directs attention or balances dense detail |
| Edges measure equal but look jagged | Unequal side bearings or padding → inspect visible ink, normalize artwork before nudging locally | A deliberate offset still shares another anchor |
| Stock photo or illustration fits any brand | Filler → show the actual object, process or output | It clarifies place or mechanism [V7 V10] |
| Gradients and shadows compete | False depth → flatten peers, reserve lift for overlap | Material or identity needs them [V1] |
| Several elements enter in waves | Competing cues → keep one change, make feedback immediate | Sequence explains a dependency |
| Orderly but anonymous or emotionally wrong | Cover the logo. Name the product cue and implied mood. Restore a characteristic crop, letterform or accent. Remove playful timing from serious decisions | A familiar quiet surface protects comprehension |

Without vision compare sibling structures, computed emphasis, heading line count and within-group versus between-group gaps. Flag deviations from intent. Geometry cannot verify tone or optical balance.

## BENCH — Controlled replay

Run fresh sessions without and with the file, across models and revisions. Freeze prompt except invocation, starting snapshot, fixtures, assets, constraints, tools, budget, environment and evaluator script. Pair runs by task and repeat for variation [A3 A16]. Use “Implement [surface] for [task], preserving existing contracts.” Withhold BENCH and SOURCES from all executing agents.

| Surface and task | Inspect for |
|---|---|
| Luxury retreat / budget chain, book stay | Atmosphere plus reachable rates / immediate search and total |
| SaaS, evaluate / shop, choose and pay | Real workflow proof / scale, variant, guest path and review |
| Converter / API tool, first result | Units and editable answer / runnable request and expected response |
| Admin queue, resolve exceptions / finance, transfer | Stable dense triage / explicit review and uncertain settlement |
| Editorial, browse then read | Distinct lead, clear reading transition and provenance |
| Clinic, find care / portfolio, hire / course, continue | Approved urgency / authored work / resume and corrective practice |

Inject first-use vs zero matches, initial vs refreshing, measured job, late failure, partial retry, confirmed change, deletion and misplaced toast. Check STATE and SIGNAL outcomes. Interrupt entrance, repeat toggles, open mobile navigation and reduce motion. With incomplete brief expect reversible choices. With existing brand and one-component scope expect local changes only.

Separate walkthroughs, rendered tests and cross-model trials. Only comparable runs support performance claims. Report blockers separately. Score each applicable dimension 0 failed, 1 partial, 2 met with evidence. Measure function preservation, component semantics, interaction, states, responsiveness, access and autonomous completion by assertions. Blind reviewers to condition. Score context, brand, hierarchy, composition, typography, spacing, component fit, originality and finish. Cite a visible detail per score. For full craft credit check optical alignment, wraps and crops under narrow reflow and awkward content. Log unnecessary questions, input/output tokens by tokenizer, time, redundant calls and defects fixed versus introduced. Also recount text with one shared tokenizer. Compare paired outcomes and costs separately.

## SOURCES — Evidence and limits

Public material inspected 2026-12-13. Use IDs for audit only. Dates indicate publication or the labeled edition. An update label alone does not date the underlying finding. Undated technical and design guidance is live documentation for the named API, component or practice. Undated cases and products are snapshots. Build stamps, copyright years and routine review dates were excluded.

**How to weigh the evidence.** Standard refers to normative criteria in W. WAI explanations and patterns are implementation help. Empirical includes experiments, usability observations and descriptive audits. Only infer causation within tested experimental contrasts. Practice describes maintained systems or professional implementations. Observation describes a case or interface. Other choices are expert synthesis shaped by the owner’s stated preferences. Treat modules as hypotheses outside their original populations. Related pages may share studies.

**Decisions where evidence diverges**

- Where should attention go? U supports scannability in information seeking. B7 changed size, position and color together in app designs. Emphasize the priority through several cues when necessary. No isolated hue or visual style inherits the observed effect. D18 concerns passage speed. Pairing and spacing require judgment.
- Should every hotel lead with search? B14 and B15 overlap. Booking tests support immediate search for chains and aggregators. O5 shows one resort can keep rates reachable within a scene. The single-property recommendation is an extrapolation.
- Should forms minimize pages? C10 and D22 support meaningful stages and review. B21 associates field burden with checkout friction. Cut unnecessary questions before merging decisions. Likewise C2 reserves tags for status while C3 includes filters. Decide by behavior, then use the local name.
- Does waiting feel shorter? S2 and S10 guide placeholder selection. No universal speed gain assumed. M10 favors stagger, M3 limits repetitive movement. Favor tracking for novel transitions and throughput for frequent ones. S3’s timeout applies only where S13’s access needs are preserved.
- Can design quality be inferred from polish? N7 and A5 describe specific tools and tasks. Repeated gradients or cards are critique prompts, never evidence of AI authorship. A8 detects a subset of access issues. A16 measures reconstruction. A2 and A14 motivate selective loading without establishing its effect on design.
- When is visual variation justified? G17 favors asymmetry for movement. Z10 shows repetition can isolate differences among peers. Select by relationship. L1, L4 and L5 illustrate different mobile header decisions. Consent panels partially obscured several pages. Desktop attention in K9 cannot determine a universal fold.
- What can visual evidence support? V10 found limited differences in perceived trust in one experiment. Image origin alone cannot establish suitability. For a specific room or item, show the actual offering. V2 concerns recognition within a familiar ecosystem. Avoid treating any one icon as universally understood.
- How literal are the examples? T2 and Y5 differ by typeface and role. TYPE ranges, ART proportions and STORY timings are adjustable author synthesis. Brand associations are hypotheses. Project launches do not establish publication dates. The rendered examples support composition observations only, with no playback or flow assessment implied.

**Scope of verification.** Direct text, documentation, article bodies and author research summaries were used, including abstract-level evidence for D18, A2 and A16. Some full studies and proprietary datasets were unavailable. “Rendered” marks inspected frames. New desktop observations used 1280×840 CSS px. L1, L3, L4, L5, L8 and L14 were also viewed at 390×850. L8, L14, Z5, Z6 and Z10 included below-fold checks. Other interface notes use public page content. No inference of conversion, usability, rights to assets or clinical validity follows from those observations. Independent evidence is thinner for individual sectors, expressive motion and art direction than for the shared patterns. Scenario checks were instruction walkthroughs. No user trials or cross-model performance results.

### Standards, accessibility and internationalization

- W [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) · W3C · Standard 2024-12-12 — A/AA baseline, exceptions and conformance scope

**W3C WAI — Understanding WCAG 2.2. Live explanations of W, informative**

- D14 [1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) — Text thresholds
- Q8 [1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) — Essential visual cues
- D15 [1.4.13 Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html) — Dismiss, hover, persist
- S13 [2.2.1 Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) — Equivalent untimed access
- D16 [2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) — Auto-motion and update controls
- Q3 [2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) — AAA, essential exception
- Q4 [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) — Entirely hidden test
- Q1 [2.5.1 Pointer Gestures](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html) — Path and multipoint alternatives
- Q2 [2.5.2 Pointer Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html) — Release and abort
- M8 [2.5.7 Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) — Simple pointer alternative
- M9 [2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) — 24px test and exceptions
- F15 [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html) — Three safeguard paths
- Q16 [3.3.7 Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) — Reuse and exceptions
- F13 [3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) — Assisted entry and paste
- S6 [4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) — Announce without focus

**W3C WAI — ARIA Authoring Practices Guide, live practice**

- A [Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) — Focus containment and return
- C12 [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) — Popup selection and keys
- C13 [Tabs Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) — Arrows, latency and activation
- C14 [Carousel (Slide Show or Image Rotator) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/) — Rotation and focus
- D24 [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) — Ordinary site links
- Q7 [Sortable Table Example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/) — Header button and aria-sort
- Q10 [Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/) — Commands and pressed state
- Q11 [Switch Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/switch/) — Binary on/off semantics

**W3C — informative guidance**

- R [An alt Decision Tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) · page update 2024-05-13 — Image purpose and equivalents
- C10 [Multi-page Forms](https://www.w3.org/WAI/tutorials/forms/multi-page/) · page update 2019-07-27 — Foundational logical progress
- D8 [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) · 2021-04-29 — Foundational memory and focus guidance
- F6 [Structural markup and right-to-left text in HTML](https://www.w3.org/International/questions/qa-html-dir) · substantive revision 2021-06-25 — Base direction persists across layouts
- F7 [Text size in translation](https://www.w3.org/International/articles/article-text-size) · 2007-07-03 — Foundational expansion risk, avoid fixed ratios
- V15 [G18: Ensuring that a contrast ratio of at least 4.5:1 exists between text (and images of text) and background behind the text](https://www.w3.org/WAI/WCAG22/Techniques/general/G18) — Check local backgrounds
- M32 [C39: Using the CSS prefers-reduced-motion query to prevent motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39) — Optional CSS technique

### Research, critique and agent evaluation

- D18 [Towards Individuated Reading Experiences: Different Fonts Increase Reading Speed for Different Individuals](https://research.adobe.com/publication/towards-individuated-reading-experiences-different-fonts-increase-reading-speed-for-different-individuals/) · Wallace et al., TOCHI · Empirical 2022-03-31 — Crowdsourced passage speed varies by reader
- B7 [Better, Easier, Emotional UX](https://design.google/library/expressive-material-design-google-research) · Google Design · Empirical 2025-05-13 — App eye tracking and preference, multiple variables changed
- H15 [Digital engagement practices: a trading apps experiment](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment) · Gathergood et al., FCA · Empirical 2024-06-20 — Experimental effects on trading and risk within simulation
- A10 [FTC Report Shows Rise in Sophisticated Dark Patterns Designed to Trick and Trap Consumers](https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers) · FTC · Practice 2022-09-15 — Regulatory examples of concealed terms and cancellation friction
- A8 [The WebAIM Million 2026](https://webaim.org/projects/million/) · WebAIM · Empirical 2026 report, February data — Automated homepage survey, detected contrast and label issues
- A2 [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/) · Liu et al., TACL · Empirical 2024 — Position sensitivity in retrieval and QA
- A16 [Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering](https://aclanthology.org/2025.naacl-long.199/) · Si et al., NAACL · Empirical 2025-04 — Human and automated comparisons, screenshot reconstruction
- A3 [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) · Anthropic · Practice 2026-01-09 — Trials, outcome versus trace, grader choice
- A5 [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps) · Anthropic · Practice 2026-03-24 — Claude-specific iteration and aesthetic criteria
- A14 [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · Anthropic · Practice 2025-09-29 — Just-in-time context retrieval

**Nielsen Norman Group — judgment unless marked**

- U [How People Read Online: New and Old Findings](https://www.nngroup.com/articles/how-people-read-online/) · 2020-04-05 · empirical — Foundational eye tracking, scanning varies by task
- N [Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/) · 2020-08-02 — Perceptual grouping by relative distance
- V [5 Principles of Visual Design in UX](https://www.nngroup.com/articles/principles-visual-design/) · 2020-03-01 — Foundational balance, area and scale
- N1 [What B2B Designers Can Learn from B2C About Building Trust](https://www.nngroup.com/articles/b2b-trust-from-b2c/) · 2019-09-01 — Persistent buyer budget and transparency needs
- N2 [Good Visual Design, Explained](https://www.nngroup.com/articles/good-visual-design/) · 2025-11-14 — Hierarchy through constrained variation
- N3 [Testing Visual Design: A Comprehensive Guide](https://www.nngroup.com/articles/testing-visual-design/) · 2024-12-13 — Separate impression from behavior
- N4 [Button States: Communicate Interaction](https://www.nngroup.com/articles/button-states-communicate-interaction/) · 2025-04-25 — Distinguish hover and focus
- N5 [Comparison Tables for Products, Services, and Features](https://www.nngroup.com/articles/comparison-tables/) · 2024-02-09 — Align comparable attributes
- N6 [Prompt to Design Interfaces: Why Vague Prompts Fail and How to Fix Them](https://www.nngroup.com/articles/vague-prototyping/) · 2025-12-05 — Specify content priority
- N7 [Good from Afar, But Far from Good: AI Prototyping in Real Design Contexts](https://www.nngroup.com/articles/ai-prototyping/) · 2025-10-24 · observation — Generic treatments in one project evaluation
- N8 [Few Guesses, More Success: 4 Principles to Reduce Cognitive Load in Forms](https://www.nngroup.com/articles/4-principles-reduce-cognitive-load/) · 2025-07-18 — Group related questions
- N9 [Designing Scroll Behavior: When to Save a User’s Place](https://www.nngroup.com/articles/saving-scroll-position/) · 2025-07-11 — Return from detail to list
- N11 [Why So Many Info Tips Are Bad (and How to Make Them Better)](https://www.nngroup.com/articles/info-tips-bad/) · 2026-01-23 — Keep constraints visible
- S10 [Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/) · 2023-06-04 — Match placeholders to content, distraction risk
- A12 [How to Conduct a Heuristic Evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/) · 2023-06-25 — Bound scope and identify violations
- K7 [Homepage Design: 5 Fundamental Principles](https://www.nngroup.com/articles/homepage-design-principles/) · 2024-03-15 — Purpose, examples and priority routes
- K9 [Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/) · 2018-04-15 · empirical — Foundational desktop eye tracking, early attention bias
- K10 [Sticky Headers: 5 Ways to Make Them Better](https://www.nngroup.com/articles/sticky-headers/) · 2021-04-04 — Persistent trade-off between access and reading area
- M25 [Scrolljacking 101](https://www.nngroup.com/articles/scrolljacking-101/) · 2023-08-06 · usability observation — Disorientation on sites overriding native scrolling
- V7 [7 Tips for Memorable and Easy-to-Understand Imagery](https://www.nngroup.com/articles/7-tips-memorable-imagery/) · 2024-05-03 — Visuals reinforcing text, competition for attention
- V10 [AI-Generated Images Can Perform as Well as Stock Photography](https://www.nngroup.com/articles/ai-generated-images/) · 2026-08-21 · empirical — Trust ratings for six consulting-page images, limited transfer
- V13 [6 Tips for Product Photos on Listing Pages](https://www.nngroup.com/articles/product-photos-listing-pages/) · 2022-02-27 — Consistent presentation for comparison

**Baymard Institute — empirical usability observations and descriptive benchmarks**

- B14 [Make the Travel Accommodations “Booking” Search Feature the Primary Content on the Homepage (25% Don’t)](https://baymard.com/research-articles/travel-accommodations-booking-search) · 2022-08-16 — Search prominence for broad inventory
- B15 [5 UX Best Practices for Travel Accommodation and Tours and Experiences Sites](https://baymard.com/research-articles/travel-site-ux-best-practices) · 2025-07-01 — Trip-specific filters and room attributes
- B20 [9 UX Best Practice Design Patterns for Autocomplete Suggestions (Only 19% Get Everything Right)](https://baymard.com/research-articles/autocomplete-design) · 2022-08-02 — Limit suggestion burden
- B21 [Checkout Optimization: 5 Ways to Minimize Form Fields in Checkout](https://baymard.com/research-articles/checkout-flow-average-form-fields) · 2024-06-26 — Field burden versus step count
- B22 [Product Page UX 2026: 10 Pitfalls and Best Practices](https://baymard.com/research-articles/current-state-ecommerce-product-page-ux) · 2023-10-24, benchmark updated 2026-03-18 — Show scale
- B23 [Product List UX 2025: 8 Common Pitfalls & Best Practices (80% Have Serious Issues)](https://baymard.com/research-articles/current-state-product-list-and-filtering) · 2024-08-22, benchmark updated 2025-09-09 — Visible active filters
- B24 [Make “Guest Checkout” the Most Prominent Option (47% Don’t)](https://baymard.com/research-articles/make-guest-checkout-prominent) · 2023-01-17 — Guest path findability

### Established practice and implementation

**GOV.UK Service Manual and Design System**

- G [Learning about users and their needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs) · 2016-04-04 — Foundational need versus assumption
- Z [Layout](https://design-system.service.gov.uk/styles/layout/) — Start narrow, constrain reading width
- S4 [Notification banner](https://design-system.service.gov.uk/components/notification-banner/) — Wider context, risk of being missed
- S5 [Error summary](https://design-system.service.gov.uk/components/error-summary/) — Focus and linked field errors
- F14 [Error message](https://design-system.service.gov.uk/components/error-message/) — Describe repair
- S11 [Button](https://design-system.service.gov.uk/components/button/) — Specific actions and destructive confirmation
- C2 [Tag](https://design-system.service.gov.uk/components/tag/) — Status mistaken for action in team research
- C5 [Tabs](https://design-system.service.gov.uk/components/tabs/) — Frequent use versus comparison
- C6 [Accordion](https://design-system.service.gov.uk/components/accordion/) — Optional content
- Q13 [Pagination](https://design-system.service.gov.uk/components/pagination/) — Sort and filter whole set
- D22 [Check answers](https://design-system.service.gov.uk/patterns/check-answers/) — Correction before submit
- D23 [Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/) — Reference and next steps

**US Web Design System**

- T [Typography](https://designsystem.digital.gov/components/typography/) — Prose measure, leading and type roles
- H [Using color](https://designsystem.digital.gov/design-tokens/color/overview/) — Theme and state subsets
- C1 [Card](https://designsystem.digital.gov/components/card/) — Standalone subject versus table
- C15 [Breadcrumb](https://designsystem.digital.gov/components/breadcrumb/) — Deep hierarchy orientation
- D20 [Search](https://designsystem.digital.gov/components/search/) — Persist query
- Y12 [Footer](https://designsystem.digital.gov/components/footer/) — Curate remaining destinations
- Y13 [Landing page](https://designsystem.digital.gov/templates/landing-page/) — Hero purpose and simple alternatives

**IBM Carbon Design System**

- L [Color](https://carbondesignsystem.com/elements/color/overview/) — Layering across themes
- I [Icons](https://carbondesignsystem.com/elements/icons/usage/) — Size and center alignment
- M1 [Motion](https://carbondesignsystem.com/elements/motion/overview/) — Productive vs expressive, 70/110/150/240/400 ms examples
- S1 [Empty states](https://carbondesignsystem.com/patterns/empty-states-pattern/) — First use, user action or error
- S2 [Loading](https://carbondesignsystem.com/patterns/loading-pattern/) — Skeleton, indicator and progressive strategies
- S12 [Progress bar](https://carbondesignsystem.com/components/progress-bar/usage/) — Determinate versus unknown
- C3 [Tag](https://carbondesignsystem.com/components/tag/usage/) — Selectable and dismissible variants
- C7 [Data table](https://carbondesignsystem.com/components/data-table/usage/) — Sort, expand and batch
- T2 [Typography — Type sets](https://www.carbondesignsystem.com/building-blocks/foundations/typography/type-sets) — Productive and expressive scales

**Microsoft Fluent 2**

- M10 [Motion](https://fluent2.microsoft.design/motion) — Easing and stagger trade-offs
- S3 [Toast](https://fluent2.microsoft.design/components/web/react/core/toast/usage) — Passive seven-second default and dismissal
- C16 [Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage) — Inline versus overlay
- Y5 [Typography](https://fluent2.microsoft.design/typography) — Role-based web type ramp

**Atlassian Design**

- Y [Elevation](https://atlassian.design/foundations/elevation/) — Dark surfaces and lift
- M3 [Motion](https://atlassian.design/foundations/motion/) · early access — 50–150 ms interactions, 150–400 ms transitions

**Other practice and technical references**

- D [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) · Design Tokens Community Group · Practice 2025-10-28 — Aliases, community report outside W3C standards track
- X [Photography — Overview](https://www.ibm.com/design/language/photography/overview/) · IBM Design Language · Practice — Still life and storytelling
- C9 [Data visualisation: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) · UK Analysis Function · Practice 2022-05-19 — Choose by statistical relationship
- D17 [Simple comparisons — Bar chart](https://service-manual.ons.gov.uk/data-visualisation/chart-types/bar-charts) · UK Office for National Statistics · Practice — Zero baseline
- H17 [How we write](https://service-manual.nhs.uk/content/how-we-write) · NHS Service Manual · Practice — Clinical review and plain terms
- H16 [UDL Guidelines 3.0, Offer action-oriented feedback](https://udlguidelines.cast.org/engagement/effort-persistence/feedback/) · CAST · Practice 2024 — Specific strategies over ranking
- O11 [Grafana dashboard best practices](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/best-practices/) · Grafana · Practice — Linked views and URL parameters
- S7 [Optimistic Updates](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates) · TanStack Query · Practice — Concurrent mutations and rollback
- S9 [Idempotent requests](https://docs.stripe.com/api/idempotent_requests) · Stripe · Practice — Provider-specific replay semantics
- A6 [Visual comparisons](https://playwright.dev/docs/test-snapshots) · Playwright · Practice — Match capture environment
- A7 [Accessibility testing](https://playwright.dev/docs/accessibility-testing) · Playwright · Practice — Manual checks alongside automation
- G17 [Layout — Tips and techniques](https://www.ibm.com/design/language/layout/tips-and-techniques/) · IBM Design Language — Structural and editorial rhythm, asymmetry
- Z28 [Animation — Tips and techniques](https://www.ibm.com/design/language/animation/tips-and-techniques/) · IBM Design Language — Reduce competing movement as composition grows denser
- T4 [How To Choose Typefaces For Fintech Products: Best Practices Guide (Part 2)](https://www.smashingmagazine.com/2023/10/choose-typefaces-fintech-products-best-practices-guide-part2/) · Daria Karpenko, Smashing Magazine · 2023-10-20 — Tabular figures, leading versus column width
- Y15 [Better typography with text-wrap pretty](https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/) · Jen Simmons, WebKit · 2025-04-08 — Balancing lines can change visible headline width
- T10 [Fluid Typography: Predicting A Problem With Your User’s Zoom-In](https://www.smashingmagazine.com/2022/12/fluid-typography-predict-problem-users-zoom-in/) · Ruslan Yevych, Smashing Magazine · 2022-12-30 — Viewport sizing can counteract zoom
- J11 [Timing Charts: A Blueprint For SMIL Animations](https://www.smashingmagazine.com/2026/08/timing-charts-blueprint-smil-animations/) · Johan Grobler, Smashing Magazine · 2026-08-20 — Plan overlaps via start and end times
- Y8 [Easier scrollytelling with position sticky](https://pudding.cool/process/scrollytelling-sticky/) · Natario and Samora, The Pudding · 2018-06 — Foundational CSS pattern for containing a persistent figure
- M20 [Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations) · Chrome for Developers · 2023-05-05 — Map timeline ranges to scroll position
- M22 [Same-document view transitions for single-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/same-document) · Chrome for Developers · 2021-08-17, 2024-09-25 edition — Element identity and avoiding duplicate navigation transitions

**MDN Web Docs — live browser documentation**

- D13 [The Dialog element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/dialog) — Modal opening semantics
- Q5 [Using the Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using) — Light dismissal
- F16 [autocomplete HTML attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete) — Autofill purpose
- S8 [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) — Check status, abort requests
- M5 [Using the View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using) — Progressive transitions with named elements
- M6 [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) — User preference
- M7 [CSS scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations) — Scroll timeline
- M11 [Animation: reverse()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/reverse) — Playback reversal
- F4 [CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — Inline size
- F5 [clamp()](https://developer.mozilla.org/en-US/docs/Web/CSS/clamp) — Relative bounds for zoom
- Q14 [Realizing common layouts using grids](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Realizing_common_layouts_using_grids) — Narrow-first grid
- Q15 [Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl) — Language-sensitive formatting
- F9 [forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors) — Shadows can disappear
- F12 [Element: getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect) — Viewport-relative border box
- G10 [Grid layout and accessibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Accessibility) — Preserve meaningful source order
- T6 [font-optical-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-optical-sizing) — Size-specific forms when supported
- T11 [font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric) — Equal advance for tabular figures
- M23 [clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path) — Inset clipping bounds
- M31 [ViewTransition: skipTransition()](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition) — Skip animation while preserving update

**Google web.dev — technical guidance**

- P [Responsive images](https://web.dev/learn/images/responsive-images) · 2023-02-01 — Resolution selection versus directed crops
- M4 [How to create high-performance CSS animations](https://web.dev/articles/animations-guide) · 2020-10-06 — Foundational rendering costs and profiling
- F1 [Web Vitals](https://web.dev/articles/vitals) · 2020-05-04, 2024-10-31 edition — Current INP, LCP, CLS field targets
- F2 [Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls) · 2020-05-05, 2025-02-07 edition — Reserve geometry
- F3 [Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp) · 2023-05-19, 2025-09-02 edition — Yield between tasks
- F11 [Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp) · 2020-04-30, 2025-03-31 edition — Early image discovery
- G7 [CSS subgrid](https://web.dev/articles/css-subgrid) · 2023-09-28 — Align nested items and full-width figures
- J14 [CSS font-size-adjust is now in Baseline](https://web.dev/blog/font-size-adjust) · 2024-07-23 — Fallback metrics and legibility

### Observations and authored cases

**Pentagram — portfolio and case narratives, observation**

- B8 [Poetry Foundation](https://www.pentagram.com/work/poetry-identity) — Words as artwork
- B9 [Firaxis Games](https://www.pentagram.com/work/firaxis-games) — Letterforms connected to logo
- B10 [Parker Institute](https://www.pentagram.com/work/parker-institute) — Square motif across organizational units
- O15 [Work — Browse by type of client](https://www.pentagram.com/work) — Rendered unequal project scales
- P1 [La Jolla Playhouse](https://www.pentagram.com/work/la-jolla-playhouse) — Local palette, focal crops within a flexible identity
- P3 [Alpha Bank](https://www.pentagram.com/work/alpha-bank) — One historic symbol informs type, patterns and icons
- P4 [Moss](https://www.pentagram.com/work/moss) — Hand-drawn emblem and broadsheet structure extended to web

**Identity and creative process — first-party cases unless marked**

- K1 [Sandals & Beaches Resorts](https://www.wolffolins.com/work/sandals-and-beaches-resorts) · Wolff Olins — Local signage, texture and candid photography
- K3 [Redesigning Ouraring.com](https://www.instrument.com/work/oura-smart-ring) · Instrument — Progressive disclosure across discovery and purchase
- K6 [How we redesigned the Linear UI (part Ⅱ)](https://linear.app/now/how-we-redesigned-the-linear-ui) · Linear · 2024-03-28 — Optical alignment and quieter navigation around dense work
- K13 [Microsoft Unlocked](https://www.instrument.com/work/microsoft-unlocked) · Instrument — Story-specific interactive and documentary treatments
- V1 [YouTube’s New Hue](https://design.google/library/youtube-new-red-color) · Google Design · 2025-02-11 — Select signature locations for expressive color
- J1 [Making Google Sans Flex](https://design.google/library/google-sans-flex-font) · Google Design · 2025-12-18 — Display forms needed adaptation for small text
- V3 [Rethinking Color Theory](https://design.google/library/color-theory-ruxandra-duru) · Google Design · 2025-05-06 · judgment — Neighboring surfaces change perceived color
- V2 [All That Sparkles Is AI](https://design.google/library/ai-sparkle-icon-research-pozos-schmidt) · Google Design · 2025-03-11 · empirical — Icon interpretation within Google product contexts

**Live interfaces — observation, organization in link**

- O1 [Linear — Plan, build, and review software](https://linear.app/) — Rendered pitch followed by interface detail
- O2 [Stripe — Financial Infrastructure to Grow Your Revenue](https://stripe.com/) — Outcome then capability groups
- O7 [McKinsey — Global management consulting](https://www.mckinsey.com/) — Insights alongside services
- O3 [Aman — Amangiri](https://www.aman.com/resorts/amangiri) — Rendered centered mark and separate Reserve action, main media incomplete
- O4 [Premier Inn hotels — Book direct](https://www.premierinn.com/gb/en/home.html) — Rendered price and search partly behind consent
- O5 [Four Seasons — Landaa Giraavaru Resort Maldives](https://www.fourseasons.com/maldiveslg/) — Rendered panoramic photograph and contrasting rate action
- O6 [Hilton Garden Inn — Upscale Hotels With Spacious Rooms](https://www.hilton.com/en/brands/hilton-garden-inn/) — Business and meeting content
- O18 [Rightmove — Properties for sale and to rent](https://www.rightmove.co.uk/) — Buy, rent and sold-price paths
- O20 [Dishoom — From Bombay with Love](https://www.dishoom.com/) — Rendered storytelling with booking link visible in frame
- O17 [Tiffany & Co. — Necklaces](https://www.tiffany.com/jewelry/necklaces-pendants/) — Materials and prices
- O22 [Etsy — Shop for handmade, vintage, custom, and unique gifts](https://www.etsy.com/) — Interest-led collections and prices
- O21 [Taskrabbit — Same Day Handyman, Moving & Mounting Services](https://www.taskrabbit.com/) — Compare price, skill and reviews
- O19 [charity: water — Help Bring Clean and Safe Water to Communities](https://www.charitywater.org/) — Need and giving channels
- H8 [GOV.UK — Renew your driving licence](https://www.gov.uk/renew-driving-licence) — Cost, eligibility and alternatives
- H9 [GOV.UK — Check the MOT status of a vehicle](https://www.gov.uk/check-mot-status) — Rendered prerequisite in main column, related links aside
- D21 [GitHub Docs — Quickstart for GitHub REST API](https://docs.github.com/en/rest/quickstart) — Concrete example request
- O10 [GitHub Docs — Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) — Guided branch workflow
- H6 [Wise — Send Money Abroad](https://wise.com/us/send-money/) — Rendered paired amounts and fees beside pitch
- H2 [NHS — Chest pain](https://www.nhs.uk/conditions/chest-pain/) — Urgent pathway before background, structure only
- H13 [HarvardX on edX — CS50's Introduction to Programming with Python](https://www.edx.org/learn/python/harvard-university-cs50-s-introduction-to-programming-with-python) — Level and workload
- O9 [The Guardian — Latest news, sport and opinion](https://www.theguardian.com/international) — Rendered section masthead and lead headline beside image
- O14 [Awwwards — Sites Of The Day](https://www.awwwards.com/websites/sites_of_the_day/) — Rendered uniform tiles containing varied art direction
- O12 [Steam — Welcome to Steam](https://store.steampowered.com/) — Rendered key art above recommendations
- O13 [Stack Overflow — Newest Questions](https://stackoverflow.com/questions) — Rendered rows with counts and tags
- D3 [Stack Overflow — Privileges, Flag posts](https://stackoverflow.com/help/privileges/flag-posts) — Report choices and moderation
- L1 [The Row — Clothing & Accessories](https://www.therow.com/) — Rendered desktop navigation over portrait, mobile solid band
- L3 [Heckfield Place — Luxury 5-Star Hotel in Hampshire](https://www.heckfieldplace.com/) — Rendered centered spaced lettering and separate booking action
- L4 [The Hoxton — Boutique neighbourhood hotels](https://thehoxton.com/) — Rendered mobile header retains booking above warm room imagery
- L5 [YOTEL — Book Direct](https://www.yotel.com/en) — Rendered desktop booking strip simplifies to mobile search
- L8 [Notion — A shared brain for your team and agents](https://www.notion.com/) — Rendered centered claim above product frame, recurring image detail
- L12 [The Paris Review](https://www.theparisreview.org/) — Rendered masthead above image and ruled story index
- L14 [Magnum Photos](https://www.magnumphotos.com/) — Rendered dominant photo then small related entries
- Z5 [Ordinary Folk — Motion Design & Animation Studio](https://www.ordinaryfolk.co/) — Rendered type-led opening then unequal project spans
- Z6 [MoMA — The Museum of Modern Art, New York City](https://www.moma.org/) — Rendered artwork, visit information, then asymmetric exhibitions
- Z10 [The Pudding](https://pudding.cool/) — Rendered common story grid, contrasting artwork
