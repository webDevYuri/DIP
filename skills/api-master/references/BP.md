# Backend preferences

## CORE — Every change

- Respect explicit scope, project conventions, existing work and public contracts. For new systems start with the framework's conventions. Trace the use case, limits and failures before choosing a design.
- Prefer the simplest readable solution that preserves correctness, security, integrity, compatibility, accessibility and required performance. Reuse existing utilities and native features when their guarantees fit. Justify added layers, endpoints, files and dependencies by real variation, failure or work avoided.
- Give each rule one owner across creation, updates, imports and retries. Keep request data isolated. Validate untrusted input server-side. Derive identity and authority from verified context. Enforce action, resource, tenant, ownership and field permissions independently of UI controls. Keep secrets private. Preserve cleanup and rollback, surface errors safely and prevent duplicate effects on retry.
- Preserve missing, unknown, invalid, unavailable, empty and zero as distinct outcomes. Use only equivalent or explicitly supported defaults. Label partial results, fail safely when required data is missing and never bypass controls. Maintain provenance. A failed query cannot establish a zero total.
- Prefer meaningful names and explicit steps over clever one-liners. Keep order, early exits, errors and effects visible. Keep clear expressions concise. Remove new dead code and unused imports. Follow the formatter. Limit comments to non-obvious constraints and preserve required notices and directives.

## MAP — Select all matching sections

Read each matching level-two section up to the next peer heading. Combine routes when needed. If ranges are unavailable, read the full reference once. Apply CORE throughout.

- Ownership, abstractions, reuse, lifecycles or providers → DESIGN
- Endpoints, input, output, authentication, access or abuse controls → API
- Persistence, queries, shared writes, external effects, jobs or retries → DATA
- Collections, growing inputs, performance, caching or parallel work → COST
- Failure handling, diagnostics, credentials, configuration or packages → OPS

## DESIGN — OOP, SOLID and design patterns

A function often suffices for a stateless decision. Use a module, closure or object when operations protect state or share a lifecycle. Expose valid transitions and make cleanup explicit. Prefer composition for independent capabilities. Separate decisions from external effects where this clarifies tests or failure handling.

| Principle | Decision |
| --- | --- |
| Single responsibility | Keep changes driven by one rule together. Extract shared logic when meaning, lifecycle and failure behavior match. Separate independent policies. |
| Open–closed | Keep a small stable branch local. When new variants repeatedly disturb unrelated callers, isolate selection and pass the policy as a strategy. |
| Liskov substitution | Use inheritance or substitution only when inputs, outputs, errors, effects and completion promises hold. A job ID cannot fulfill a promise of finished output. |
| Interface segregation | Give callers only needed operations. Split capabilities when implementations must fake support. |
| Dependency inversion | Define the operation from the use case. A function may suffice. Adapt provider types and errors at the boundary. Expose differing semantics explicitly. |

Use existing extension points first. Consider a transition table for scattered lifecycle checks. Avoid pass-through wrappers and arbitrary size limits. Verify shared contracts across providers, including failure and completion.

## API — Contracts and safeguards

- Reuse an operation when intent, permissions and lifecycle match. Separate distinct business or security boundaries. Preserve methods, routes and response shapes. Scope breaking changes explicitly and plan migration.
- Accept only supported inputs. Validate applicable path, query, header, body and file data for type, format, length, range and allowed values. Prefer native validation. Enforce rules at their authoritative layer and repeat checks only for distinct trust boundaries.
- Use established authentication and authorization. Identify the actor from verified server context, authorize targets independently and derive ownership, prices and permissions server-side. Public access must be intentional.
- Apply established rate limits based on cost, risk and legitimate traffic. Tighten for authentication, recovery, codes, expensive processing and provider calls. Select relevant identity, recipient, resource or IP keys. Account for trusted proxies, shared infrastructure and distributed enforcement. Provide retry guidance where available.
- Select only needed fields and relationships. Keep sensitive data and internals private. Paginate large collections. Use meaningful statuses and concise, actionable messages. Distinguish acceptance, completion, rejection and partial failure. Avoid redundant success metadata.

## DATA — Persistence, concurrency and effects

- Filter, join, aggregate and limit near the source when semantics permit. Select required rows and columns. Prefer safe ORM or query builder operations. Justify raw SQL and parameterize values. Check plans and write overhead before adding a performance index.
- Replace per-row queries with scoped joins or bounded batches. Preserve tenant boundaries, matching rules, duplicates, order, hooks, effects and consistency across pages. Limit buffered rows and bytes even when keys repeat.
- Use transactions for changes that must commit together. Enforce contested limits at the data owner through constraints, conditional writes or sufficient isolation and locking. A check followed by a write can race inside a transaction.
- Enforce idempotency across workers. Tie retries to the same intent and record the outcome atomically with local changes where needed. External calls survive rollback. Use provider deduplication or reconcile uncertain outcomes before repeating effects.
- Before adding a queue define acceptance, completion, retries, recovery and partial failure. For shared writes test competing requests at the limit and replay a request. Assert final state and effect counts.

## COST — Data structures and algorithms (DSA)

Identify what grows, repeated operations and update frequency. Check enforced limits, payloads and concurrency. Small fixtures cannot establish production bounds. Bound uncertain workloads and flag consequential assumptions. Act on documented limits and evident growth risks.

| Workload | Starting point | Check |
| --- | --- | --- |
| One lookup in a small bounded input | Scan and stop when valid. | Building an index or sorting may cost more. |
| Repeated membership, grouping or joins | Consider a set or map built once per relevant change. Group values if keys repeat. | Equality, memory, duplicates, order, invalidation and cost of emitting all matches. |
| Search or ranking | Prefer library sorting. Consider binary search on sorted indexable data or a bounded heap for streaming top `k`. | Include sorting and update costs. Define ties and deterministic output. |
| Worklists or graphs | Queue for FIFO or breadth-first traversal, stack for depth-first traversal, priority queue for ranked work. | Guard cycles and recursion depth. Breadth-first minimizes hops. Minimum cost depends on weights. |
| Large or remote datasets | Start with scoped queries. Batch or stream large results. | Count round trips, rows read, bytes, serialization, peak memory and concurrent work. |

For `n` membership checks over `m` local records, repeated scans can cost `O(n × m)`. Building a hash set once gives expected `O(m + n)` time and `O(m)` extra space for fixed-cost keys. Count I/O inside loops and callbacks before optimizing local computation.

Define cache freshness, access boundaries and invalidation. Bound parallel work and handle partial failure. Compare outputs, errors, order and effects against a simple baseline, including boundary and duplicate cases. Support speed claims with representative measurements.

## OPS — Failures and operations

- Handle specific errors where recovery, translation, cleanup or compensation is possible. Centralize unexpected faults. Preserve diagnostic causes and stacks internally. Release resources, honor rollback and return safe, accurate errors. Never swallow failures, catch only to rethrow unchanged or log twice.
- Use structured, actionable logs with appropriate severity. Preserve required audit events. Redact sensitive context. Never log tokens, credentials, unnecessary personal data or entire payloads.
- Keep deployment-specific settings and secrets in environment configuration or a secret manager. Follow native configuration and caching conventions. Use constants or configuration for ordinary settings. Validate required values and fail explicitly when absent. Avoid speculative overrides.
- Never hardcode, commit or expose secrets in responses, logs, client code, seeds or tests. Use non-secret placeholders and isolated synthetic fixtures. No production fallback credentials. Provision initial accounts securely and use established password hashing.
- Add packages only for useful capability or reduced maintenance risk. Check compatibility, security, upkeep, runtime cost and operational impact. Avoid unrelated upgrades and tooling.
