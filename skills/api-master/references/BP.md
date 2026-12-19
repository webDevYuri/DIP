# Backend Preferences (BP)

Choose the simplest design that meets the contract. Protect correctness, security, data integrity, compatibility, accessibility and required performance. Count the effort to understand, test, operate and change the solution. Decide routine matters directly. Explain only material tradeoffs.

## 1. Architecture and Ownership

- Follow the project's architecture, naming and layout. For new systems, start with the framework's conventions and the expected workload.
- Give each business rule one authoritative owner. Trace all relevant paths, including creation, edits, imports and retries. Enforce the same invariants wherever the rule applies.
- A function often suffices for a stateless decision. Use a module, closure or object when related operations must protect shared state or a lifecycle. Expose valid transitions, isolate request data and make cleanup explicit. Separate decisions from external effects where it clarifies failures or tests.

## 2. Readability and Scope

- Prefer readable code over a clever one-liner. Use meaningful names, intermediate values and explicit branches when they reveal intent. Keep evaluation order, early exits and side effects visible. Retain concise expressions that are already clear.
- Extract shared logic when the rule, lifecycle and failure behavior should change together. Keep incidental similarities separate. Avoid pass-through layers, arbitrary size limits and files that only add navigation.
- Follow the formatter. Remove dead code, unused imports and needless nesting in the change. Reserve comments for non-obvious constraints, security assumptions or workarounds. Preserve legal notices and tooling directives.

## 3. OOP, SOLID and Design Patterns

Use the language's natural tools. Prefer composition for independent capabilities. Before adding a pattern, identify the actual variation, failure or repeated work it addresses. Use existing extension points first.

| Principle | Decision |
| --- | --- |
| Single responsibility | Keep operations that change for the same reason together. Separate policies when changing one puts another at risk. |
| Open–closed | Keep a local branch for a small stable set. If adding a policy repeatedly changes unrelated callers, isolate selection and pass the policy as a strategy. |
| Liskov substitution | Use inheritance or interchangeable implementations only when each honors accepted inputs, outputs, errors, side effects and completion guarantees. A job ID cannot fulfill a promise of finished output. |
| Interface segregation | Expose only the capabilities each caller needs. Split contracts that force implementations to fake support. |
| Dependency inversion | Let the use case define the required operation. A function may suffice. Use an adapter for provider types and errors when the behavior matches. Expose different completion semantics explicitly. |

Consider a transition table when scattered lifecycle checks disagree. Keep a straightforward path direct.

## 4. Framework-Native Functionality

Check built-in validation, authentication, authorization, pagination, caching, queues, transactions, rate limiting and error handling before writing custom code. Reuse project utilities or standard library features when their guarantees fit. Prefer native validators over custom patterns.

## 5. API Design

- Model business operations. Reuse an endpoint when intent, permissions and lifecycle match. For instance, sending and resending a code may share an operation if they have the same safeguards.
- Separate operations when business semantics, security boundaries or lifecycles differ. Follow established routes, methods and contracts. Scope breaking changes explicitly and plan migration for affected consumers.

## 6. Request Payloads

- Accept only required inputs and supported options. Derive the actor from verified server-side authentication. Validate and authorize any target resource or user independently.
- Determine permissions, ownership, prices and other authoritative values on the server. Never trust client assertions of authority.

## 7. API Responses

- Select only required fields, relationships and metadata through explicit projections or serializers. Paginate potentially large collections. Keep secrets, sensitive fields and implementation details private.
- Use the project's response shape and meaningful HTTP statuses. Distinguish rejection, acceptance, completion and partial failure. Give concise, actionable messages and useful validation details. Avoid redundant success flags.

## 8. Validation

- Validate applicable inputs server-side, including path and query parameters, body fields, headers, and files. Use framework-native validation where suitable.
- Validate types, formats, lengths, ranges, allowed values, and required fields. Define the accepted input contract rather than blindly persisting arbitrary request data.
- Enforce business rules at the appropriate authoritative layer; frontend validation is for usability, not security. Avoid duplicate validation unless it protects a distinct trust boundary or invariant.

## 9. Authentication and Authorization

- Prefer established, secure authentication mechanisms and verified identity context. Do not reinvent authentication unnecessarily.
- Enforce action, resource, ownership, tenant, and field-level permissions as applicable. Authentication alone is not authorization.
- Never rely on frontend visibility or client-provided roles, ownership, or identity for access control. Public endpoints must be intentionally public.

## 10. Rate Limiting and Abuse Prevention

- Apply appropriate rate limiting to endpoints using native or established project mechanisms. Choose limits based on purpose, abuse risk, resource cost, and legitimate traffic.
- Apply stricter controls where justified, especially login, OTP sending and verification, recovery, expensive processing, and external-provider calls.
- Choose appropriate IP, authenticated identity, account/recipient, resource, or combined keys. Account for shared infrastructure, trusted proxy configuration, and distributed enforcement where applicable.
- Return appropriate rate-limit responses and retry information when available. Do not use rate limiting as a substitute for authorization or correctness controls.

## 11. Error Handling and Exceptions

- Handle errors where recovery, translation, cleanup or compensation is possible. Centralize unexpected failures. Avoid redundant catches and duplicate logs.
- Distinguish expected business errors from unexpected faults. Handle specific failures and preserve causes and diagnostic stacks internally. Release resources and honor rollback guarantees. Never swallow unexpected failures or report false success. Return safe, accurate errors to callers.

## 12. Data Access, Concurrency and Retries

- Filter, join, aggregate and limit near the source when semantics permit. Retrieve only required columns and rows. Prefer safe ORM or query builder operations. Justify raw SQL and parameterize values.
- Replace per-row queries with scoped joins or bounded batches. Preserve tenant boundaries, matching rules, duplicate records, required order, hooks, side effects and consistency across pages. Check query plans and write overhead before adding a performance index.
- Use transactions for changes that must commit together. Enforce contested invariants at the data owner with a constraint, conditional write, or transaction with sufficient isolation and locking. A separate check and write can race even inside a transaction.
- Define how to recognize the same intent on retry and enforce idempotency across workers. Record the outcome atomically with local changes when needed. External calls survive database rollback. Use provider deduplication or reconcile ambiguous outcomes before repeating a side effect.

## 13. Configuration and Environment Variables

- Keep `.env` for secrets and deployment-specific settings. Use native configuration or constants for ordinary settings. Avoid duplicate configuration and speculative overrides.
- Follow the framework's configuration and caching conventions. Validate required settings. Use explicit defaults only where their meaning is established.

## 14. Dependencies

Prefer existing capabilities. Add a package only for meaningful functionality or reduced maintenance risk. Check compatibility, security, upkeep, runtime cost and operational needs. Keep unrelated tooling and upgrades out of scope.

## 15. Logging

- Prefer centralized, structured, actionable logging with appropriate severity and useful diagnostic context.
- Avoid noisy routine logs and duplicate exception entries. Preserve required security, operational, and business audit events.
- Never log passwords, tokens, credentials, or unnecessary sensitive personal information. Redact sensitive context and avoid dumping entire requests or responses.

## 16. Data Structures and Algorithms (DSA)

Identify what grows, how often each operation runs and when the data changes. Check enforced limits, payload sizes and concurrency. Small fixtures reveal little about production bounds. When scale is unknown, bound work and flag assumptions that could change the decision.

| Workload | Starting point | Cost or guarantee to check |
| --- | --- | --- |
| One lookup in a small bounded input | Scan directly and stop when valid. | Building an index or sorting may cost more than the scan. |
| Repeated membership, grouping or matching | Consider a set for membership or a map of keys to values or groups. Build once per relevant change. | Check equality, duplicates, output order, memory and invalidation. Include the cost of emitting all matches. |
| Ordered search or ranking | Prefer library sorting. Consider binary search for frequent lookups on sorted, indexable data or a bounded heap for the top `k` in a large stream. | Count sorting and update costs. Define tie handling and deterministic output. |
| Worklists and graphs | Use a queue for FIFO or breadth-first traversal, a stack for depth-first traversal and a priority queue for ranked work. | Guard against cycles and deep recursion. Breadth-first search minimizes hops. For minimum cost, account for edge weights. |
| Large or remote data | Start with a scoped query. Batch or stream when the full result is too costly to hold. | Count round trips, rows read, bytes transferred, serialization, peak memory and concurrent work. Preserve order and scope. |

For `n` membership checks over `m` local records, repeated scans can take `O(n × m)` time. A hash set built once can take expected `O(m + n)` total time and `O(m)` extra space for fixed-cost keys. Rebuilding it inside the loop loses that advantage. Count I/O inside callbacks and loops before optimizing local operations.

- Cache only with defined freshness, invalidation and access boundaries.
- Bound parallel work and decide how to handle partial failure. Before adding a queue, define acceptance, completion, retries and recovery. Prefer existing facilities.

## 17. Testing and Verification

- Use existing project checks. Verify the requested outcome, most credible failure, invalid inputs, access boundaries and affected callers. Match coverage to risk.
- For shared writes, test competing requests at the limit and replay a request. Assert the final state and number of external effects. For interchangeable providers, verify the same contract including failure and completion.
- For refactors and optimizations, compare outputs, errors, ordering and effects against a simple baseline. Include relevant empty, duplicate and boundary cases. Use growth estimates to identify risks and representative measurements to support performance claims.

## 18. Refactoring and Scope Management

Preserve existing developer work. Change supported behavior, security controls or public contracts only within explicit scope. Skip unrelated cleanup. Keep a new layer, endpoint, dependency or setting only if it prevents a concrete failure, isolates real variation or avoids meaningful work. A known race or documented growth limit is enough reason to act.

## 19. Fallbacks, Defaults and Data Integrity

- Preserve meaning and provenance. Distinguish missing, unknown, unavailable, invalid, empty and zero. A failed query cannot establish a zero total. Never silently substitute unrelated, stale or invented data.
- Allow semantically equivalent or explicitly supported fallbacks. Leave absent optional values unset or clearly label presentation placeholders. Make partial results visible. Fail explicitly when a required value is unavailable and continuing would be incorrect.
- Never let a default bypass authentication, authorization, validation, required configuration or other security controls.

## 20. Credentials and Secret Management

- Never hardcode real credentials, passwords, API keys, tokens, signing keys, or other secrets in source code, configuration committed to version control, seeders, or tests.
- Obtain secrets through environment variables or an appropriate secret-management mechanism. Follow secure existing project conventions. Use clearly non-secret placeholders in examples and synthetic values in isolated test fixtures.
- Never commit real secrets, expose server-side secrets to client code, or include them in responses, logs, or error messages.
- Do not introduce default production credentials or insecure fallback secrets. Fail explicitly when required credentials are missing. Provision initial accounts through secure mechanisms and hash passwords using established framework functionality.
