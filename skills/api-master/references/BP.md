# Backend Preferences (BP)

Apply these preferences to backend development, API design, maintenance, and refactoring. They are pragmatic guidelines, not a mandatory architecture. Respect explicit project requirements, established contracts, and framework conventions. Never trade correctness, security, or data integrity for simplicity.

## 1. Architecture and Project Conventions

- In existing projects, follow the established architecture, directory structure, naming, and coding conventions. Do not introduce a competing architecture without a justified need.
- For new projects, follow established practices for the selected framework, language, and application complexity.
- Prefer the simplest correct, secure, maintainable implementation. Introduce patterns and abstractions when they solve an actual problem, not merely to satisfy a convention.

## 2. Clean Code and Readability

- Write self-documenting code with meaningful names, clear responsibilities, and straightforward control flow.
- Prefer no comments when the code communicates its intent. Reserve concise comments for non-obvious business constraints, security assumptions, technical decisions, or necessary workarounds. Preserve required legal notices and tooling directives.
- Avoid verbose documentation of obvious operations, unnecessary nesting, dead code, and unused imports. Follow the project's formatter and style conventions.

## 3. File Organization and Separation of Concerns

- Separate responsibilities where doing so improves cohesion, readability, testability, or reuse. More files do not automatically mean cleaner code.
- Introduce services, repositories, DTOs, interfaces, mappers, and helpers only when justified by existing conventions or tangible value. Avoid redundant wrappers and pass-through layers.
- Keep related logic together when splitting it adds navigation overhead without meaningful benefit. Balance responsibility, complexity, and readability rather than enforcing arbitrary file or function sizes.

## 4. Framework-Native Functionality

- Prefer suitable framework-native features, standard library functionality, and existing project utilities over custom implementations.
- Check available capabilities before reinventing validation, authentication, authorization, pagination, caching, queues, transactions, rate limiting, or exception handling.
- Prefer built-in validators over unnecessary custom regular expressions (e.g., Laravel's `email` rule). Use custom implementations only when native behavior cannot satisfy the actual requirement.

## 5. API Design

- Design endpoints around meaningful business operations, not individual buttons, screens, or internal implementation steps.
- Before adding an endpoint, determine whether an existing operation can naturally and securely accommodate the behavior. Avoid redundant endpoints and unnecessary fragmentation.
- For example, an OTP-based login flow may use one endpoint for initial OTP sending and resending, and a login endpoint that validates and securely consumes the OTP before establishing a session. Separate resend and verification endpoints are unnecessary when they have no distinct responsibility. This is an illustration, not a mandatory authentication architecture.
- Keep operations separate when their business semantics, permissions, security boundaries, or lifecycle genuinely differ. Do not create oversized endpoints that combine unrelated responsibilities.
- Use appropriate HTTP methods, consistent route naming, and established API contracts. Do not break existing consumers without explicit scope and a migration plan where needed.

## 6. Request Payloads

- Accept only information necessary for the operation. Avoid redundant fields and unnecessarily complex payloads.
- Derive the acting user's identity from the verified server-side authentication context. Do not require the frontend to submit its own `user_id` for an authenticated operation such as creating a reservation.
- Distinguish the acting identity from a target resource or user ID legitimately required by an authorized operation (e.g., an administrator acting on behalf of a customer). Validate and authorize the target independently.
- Derive authoritative prices, ownership, permissions, and other security-sensitive business values on the server. Do not trust client-supplied assertions of authority.

## 7. API Responses

- Return only fields, relationships, and metadata needed by the consuming client. Avoid returning entire database models by default; use explicit field selection or framework-native serializers where appropriate.
- Never expose secrets, sensitive fields, or internal implementation details. Preserve required response contracts and use pagination for potentially large collections.
- Use semantically appropriate HTTP status codes and consistent project response structures. Typical examples: `200` success, `201` creation, `204` success without a body, `400` malformed request, `401` missing or invalid authentication, `403` insufficient permission, `404` not found, `409` conflict, `422` validation failure where appropriate, `429` rate limit exceeded, and `500` unexpected server failure.
- Keep messages concise, clear, and actionable (e.g., "Reservation created."). Avoid redundant success metadata, verbose explanations, and misleading success responses. Include useful validation details when required.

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

- Use try-catch only when the handler can meaningfully recover, translate a known failure, perform required cleanup, compensate, or handle an error at an appropriate boundary.
- Prefer centralized exception handling for unexpected failures. Avoid wrapping every method in try-catch, catching solely to rethrow unchanged, duplicating handlers, or logging the same error at multiple layers.
- Catch specific exceptions where practical. Preserve error causes and stack information for internal diagnostics; distinguish expected validation/business failures from unexpected system errors.
- Never silently swallow unexpected exceptions or return success after failure. Preserve rollback and cleanup guarantees; use finally or native resource-management mechanisms where appropriate.
- Return safe, accurate client-facing errors without exposing internal details.

## 12. Database and Query Efficiency

- Retrieve only necessary columns and records. Avoid N+1 queries, unnecessary eager loading, unbounded collections, and redundant database round trips.
- Prefer safe ORM/query-builder operations and parameterized queries. Use raw SQL when justified, not by default.
- Use appropriate indexes and database constraints based on query patterns and actual integrity requirements.
- Use transactions when operations require atomicity. Consider concurrent requests, isolation, locking, conditional writes, and constraints when preserving shared invariants. A transaction alone does not prevent every race condition.
- Prefer suitable bulk operations when they preserve required behavior, including relevant hooks and side effects. Account for external effects that cannot be rolled back with the database.

## 13. Configuration and Environment Variables

- Keep `.env` focused on secrets and genuinely environment-specific settings. Use native configuration files or constants for ordinary application settings that do not need deployment-time overrides.
- Do not turn every constant, limit, label, or feature setting into an environment variable. Centralize shared values when useful; avoid unnecessary indirection and duplicated configuration.
- Follow the framework's configuration and caching conventions. Validate required configuration and use explicit, safe defaults only when their meaning is established.

## 14. Dependencies

- Reuse suitable existing dependencies, framework capabilities, and standard libraries before adding packages.
- Introduce dependencies only when they provide meaningful functionality or reduce justified maintenance risk. Consider compatibility, security, maintenance, bundle/runtime cost, and operational requirements.
- Avoid unrelated dependency upgrades and unnecessary tooling. Do not add a package for trivial functionality already available in the project.

## 15. Logging

- Prefer centralized, structured, actionable logging with appropriate severity and useful diagnostic context.
- Avoid noisy routine logs and duplicate exception entries. Preserve required security, operational, and business audit events.
- Never log passwords, tokens, credentials, or unnecessary sensitive personal information. Redact sensitive context and avoid dumping entire requests or responses.

## 16. Performance

- Avoid unnecessary computation, database queries, network calls, serialization, and abstraction overhead. Keep payloads and resource consumption proportional to the task.
- Use caching, batching, or asynchronous processing when they provide meaningful benefits and preserve correctness. Consider authorization, cache invalidation, consistency, retries, and failure behavior.
- Avoid premature optimization. Prefer measurable improvements; do not sacrifice maintainability or accuracy for speculative gains.

## 17. Testing and Verification

- Verify implemented or modified functionality using existing test tools and conventions. Cover successful operations, invalid inputs, relevant failure paths, and authentication and authorization boundaries.
- Test relevant business invariants, concurrency, idempotency, and regressions according to the change's risk and complexity.
- Prefer meaningful, maintainable tests over redundant tests that merely increase counts. Report tests actually performed and material verification limitations.

## 18. Refactoring and Scope Management

- Preserve existing functionality, business rules, security controls, and public contracts unless changing them is explicitly within scope.
- Avoid unrelated modifications, unnecessary architectural changes, and rewriting working code solely to match a preferred pattern.
- Distinguish necessary changes from optional improvements. Keep changes focused and verify affected behavior. Do not silently discard existing developer work.

## 19. Fallbacks, Defaults, and Data Integrity

- Do not introduce fallbacks merely to hide null values, missing records, failed retrievals, or visible errors. Preserve the semantic meaning, provenance, and accuracy of data.
- Distinguish missing, unknown, unavailable, invalid, empty, and zero values. Never substitute unrelated, outdated, fabricated, or contextually incorrect data for authoritative records.
- For example, a missing current customer email must not silently become an email from a previous order; historical order contact details may differ from the current customer record. A failed revenue query must not silently produce zero revenue. Zero is valid only when the underlying result or defined calculation establishes zero.
- Use fallbacks only when semantically equivalent or explicitly supported by business requirements. Safe defaults for optional settings (such as pagination size) and clearly identified presentation placeholders are acceptable when they do not misrepresent actual data.
- If a required value is unavailable and proceeding would produce incorrect behavior, fail explicitly. For optional data, preserve its missing state or communicate unavailability accurately. Do not hide partial results or failed calculations behind apparently complete reports.
- Never let a fallback bypass authentication, authorization, validation, required configuration, or other security controls. Never sacrifice data integrity for convenience.

## 20. Credentials and Secret Management

- Never hardcode real credentials, passwords, API keys, tokens, signing keys, or other secrets in source code, configuration committed to version control, seeders, or tests.
- Obtain secrets through environment variables or an appropriate secret-management mechanism. Follow secure existing project conventions. Use clearly non-secret placeholders in examples and synthetic values in isolated test fixtures.
- Never commit real secrets, expose server-side secrets to client code, or include them in responses, logs, or error messages.
- Do not introduce default production credentials or insecure fallback secrets. Fail explicitly when required credentials are missing. Provision initial accounts through secure mechanisms and hash passwords using established framework functionality.

## Guiding Principle

Every additional file, endpoint, abstraction, dependency, configuration variable, payload field, and comment should justify its existence. Prefer minimum necessary complexity without compromising security, correctness, data integrity, performance, readability, or maintainability. Missing data is preferable to misleading data; explicit failure is preferable to silently incorrect behavior.
