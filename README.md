# Worth UI Workspace

Extracted from [recnepspencer/worth@905b16625281862f221d02f968803b136cb637c0](https://github.com/recnepspencer/worth/tree/905b16625281862f221d02f968803b136cb637c0/workspaces/worth-ui). The workspace pins its Worth dependencies to that revision.

The upstream revision has retired the `worth-query` package. Full workspace Cargo resolution and lockfile regeneration are blocked pending the [Query host migration](https://github.com/recnepspencer/worth/issues/262). UI qualification scripts use the standalone layout (`crates/`, `apps/`, `plans/`, and `tools/`).

This workspace is the dedicated home for the Worth UI product facade,
DSL-to-runtime application lifecycle, Query binding edge, host contract,
native and headless mechanics, and certification surfaces.

## Canonical Reading Order

1. [AI discovery](./AI_README.md)
2. [Architecture](./docs/architecture.md)
3. [Authored composition](./docs/authored-composition.md)
4. [Interaction and intents](./docs/interaction-and-intents.md)
5. [Runtime services](./docs/runtime-services.md)
6. [Application lifecycle](./docs/application-lifecycle.md)
7. [Native host platform](./docs/native-host-platform.md)
8. [Application inspection](./docs/inspection.md)
9. [Runtime subsystems](./docs/runtime-subsystems.md)
10. [Query-backed UI views](./docs/query-binding.md)
11. [Milestone 3.10.1 migration](./docs/migration-3.10.1.md)

The longer contributor orientation is
[docs/worth-ui-readme.md](./docs/worth-ui-readme.md). Roadmap and milestone
specifications remain under `plans` at the repository root.

## Dependency Direction

- `worth-ui` is the public product facade. Query-backed UI work enters through
  `worth_ui::facade::query_binding`; application lifecycle stays under
  `worth_ui::facade::app`. Product code does not import the binding crate
  directly or acquire Query authority through a workspace extension trait.
- `worth-ui-query-binding` is the only production crate in this workspace that
  translates Worth Query authority into Worth UI artifacts.
- `worth-ui-runtime` owns UI admission, graph/allocation behavior, framework
  turns, typed intent admission and execution, the six sibling runtime-service
  owners, non-publishing service proposal compilation, and mounted runtime
  truth; it consumes binding-owned UI artifacts and does not import Query
  directly.
- `worth-ui-host-contract` owns host protocol revision 6 and the sealed
  revision-5 mounted-frame and presentation schemas for
  initial/delta/unchanged work. `worth-ui-host-headless` and
  `worth-ui-host-native` consume only that contract; neither imports runtime.
- `worth-ui-native-platform` owns effect-free native application preparation
  and the one-shot platform binding. It is the sole native-display entrypoint.
- `worth-ui-certification` proves the public lifecycle and structural
  anti-bypass boundaries through production facades.

For projected product data, install Query through the public host contract,
register the returned shape-specific projection on `WorthUi::app()`, and feed
Query-issued observations into the ordinary application rebind path. See
[Query-backed UI views](./docs/query-binding.md) for the compiled registration
grammar and [Application lifecycle](./docs/application-lifecycle.md) for the
permanent Platform Pulse journey.

For product actions, follow native input through a presentation-bound semantic
interaction, typed route and payload, UI admission, and the exact application
provider. Product or Query mutation then performs its own admission before the
declared consequence enters ordinary rebind. See
[Interaction and intents](./docs/interaction-and-intents.md); a control,
renderer, adapter, or admitted UI request owns no callback or domain authority.

For portal, focus, motion, command routing, scroll, and selection, begin with
[Runtime services](./docs/runtime-services.md). Application code declares
policies and typed destinations through the public facade. It never imports a
mutable owner, calls one family from another, or treats a service receipt as
Query authority.
