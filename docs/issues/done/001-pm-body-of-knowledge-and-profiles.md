# Issue #1: Composable PM Body of Knowledge and Project Profiles in spec-kit-pm

**Status**: Implemented
**Type**: Enhancement
**Priority**: high
**Created**: 2026-12-17
**Closed**: 2026-12-17
**GitHub**: #1
**Translation**: Czech version in [001-pm-body-of-knowledge-and-profiles.cs.md](001-pm-body-of-knowledge-and-profiles.cs.md);
this English file takes precedence

## Summary

Extend the kit in `submodule/spec-kit-pm` with a **body of knowledge** (`body-of-knowledge/`): a
catalogue of project management standards, methodologies, frameworks, approaches, techniques and
tools. Every item is a separate module with a machine-readable description (`manifest.json`) and
instructions for AI agents and people (Markdown). A project is then managed by a **profile** that
composes its own combination of modules (composition instead of inheritance), without copying
their content.

The kit must not be a collection of copied texts: for licensed content (PRINCE2, ISO, PMBOK,
SAFe, ...) it holds only its own short description, a reference to the source and a description of
how to obtain the source legally.

## Context

### Current State of the Kit

The kit existed before this issue. It contains templates (`templates/`), principles
(`principles/`, for example Copy & Adapt), agents (`agents/`), workflows (`workflows/`), data
contracts (`contracts/`, JSON Schema), reference scripts (`scripts/python/`), the `specpm` CLI
(`src/specify_cli/`) and tests (`tests/`). The rules of the kit are in
`submodule/spec-kit-pm/CLAUDE.md` and apply to this work as well: all persisted content in English,
`.cs.md` only as a translation, camelCase keys in JSON, a contract for every machine-readable file,
tests with `uv run pytest`.

Today the directory `profiles/` is used for **company customization**
(`profiles/example-company/identity.yml`, section *Profiles (Company Customization)* of `README.md`),
not for composing methodologies.

### Manual Drafts (Uncommitted, in the Submodule)

The author of the issue prepared these files by hand as **inspiration**. They are not finished
solutions:

| File | State |
| ---- | ----- |
| `body-of-knowledge/techniques/risk-management/pre-mortem/manifest.json` | Filled-in module manifest (`id`, `name`, `type`, `category`, `version`, `description`, `applicablePhases`, `compatibleWith`) |
| `body-of-knowledge/techniques/risk-management/pre-mortem/instructions.md` | Empty |
| `body-of-knowledge/techniques/risk-management/pre-mortem/README.cs.md` | One sentence: the manifest lets AI agents find and use modules automatically |
| `body-of-knowledge/techniques/risk-management/pre-mortem/{examples,schemas,templates}/` | Empty directories, proposed module structure |
| `profiles/ai-innovation/manifest.json` | Filled-in profile: lists `standards`, `methodologies`, `frameworks`, `approaches`, `techniques` by module `id` |
| `profiles/ai-innovation/{README.md,lifecycle.json,gates.json,governance.json,roles.json}` | Empty, proposed profile structure |
| `profiles/README.cs.md` | One sentence: profiles are the most important part, they compose combinations without duplication |

The source material (categories and lists of items) is in the section
[Source Material](#source-material) at the end of this file.

## Problem

- The kit says *how* to plan and check a project, but it has no structured overview of the
  methods a project chooses from, and no way to record the choice in a machine-readable form.
- A project should not be bound to one methodology (only PRINCE2, only Scrum). It needs a
  combination that fits its character, for example an AI project: ISO 21502 + PRINCE2 + CRISP-DM +
  Stage-Gate + Scrum + Lean Startup + the techniques RACI, Pre-mortem, WBS, MoSCoW.
- Some sources are paid or licensed; copying their content into the kit would break the licenses.

## Requirements

### 1. Licenses and Sources

1. The kit is a tool, not a collection of downloaded information.
2. A module of a licensed source contains only its own short description (in its own words), a
   reference to the owner, the type of license and how to obtain the source legally (buy,
   download, where it is free).
3. The manifest carries this in a machine-readable form (for example `source`, `license`,
   `access`); the implementation proposes the exact fields.
4. No copied texts, tables or diagrams from licensed sources.

### 2. Categories

Six categories as in the table [Basic Differences](#basic-differences): standard, methodology,
framework, approach, technique, tool. The value `type` in the manifest is one of them. The category
"tool" has no items yet; the structure must allow it.

### 3. Body of Knowledge Module

1. One module = one directory `body-of-knowledge/<category>/.../<id>/`. Whether the group level
   (`techniques/risk-management/`) of the manual draft stays is decided and documented by the
   implementation.
2. Required: `manifest.json` and `instructions.md` (instructions for an AI agent and a person: when
   to use the module, inputs, steps, outputs, checks). Optional: `templates/`, `schemas/`,
   `examples/`.
3. Every module has its own version (semver) and is versioned independently of the kit.
4. The manifest lets an agent find a module and decide whether to use it: phases
   (`applicablePhases`), compatibility (`compatibleWith`), groups by approach (see item 5).
5. The second view of the source material
   ([Overview by Management Approach](#overview-by-management-approach): agile, innovative and
   experimental, more groups to come) is recorded as a property of the module (for example a list
   of groups), not as a second copy of the content. The overview tables are generated from the
   manifests or checked by a test.
6. The manual draft `pre-mortem` is finished first, as the example module.

### 4. Profiles

1. A profile composes modules by `id` (as `profiles/ai-innovation/manifest.json` does) and does
   not copy their content.
2. A profile can add its own lifecycle, gates, governance and roles (`lifecycle.json`,
   `gates.json`, `governance.json`, `roles.json`). The implementation decides which of them are
   needed in the first version; no empty file without a contract is created.
3. A reference to a module that does not exist is an error that a test catches.
4. `ai-innovation` is finished as the example profile.
5. Link to the project: the Charter (`templates/project/charter.md`) can name the profile of the
   project. The implementation proposes whether and how.

### 5. Contracts, CLI and Documentation

1. JSON Schema for the module manifest and the profile manifest in `contracts/`, following
   `contracts/README.md`.
2. The new directory `body-of-knowledge` in `KIT_ITEMS` (`src/specify_cli/_assets.py`) and in
   `force-include` (`pyproject.toml`).
3. Update `README.md` (+ `README.cs.md`) and the structure in `CLAUDE.md` of the kit.
4. The relation to existing parts is described and has no duplicates:
   - **principles**: Copy & Adapt is in the source material also as an approach; the approach
     module links to the principle and does not repeat it
   - **agents**: `agents/pm.md` and `agents/risk-analyst.md` can find and use the modules of the
     profile (for example risk-analyst uses Pre-mortem)
   - **templates**: the output of a module connects to existing templates (Pre-mortem -> risk
     register)
5. The Czech files of the manual drafts (`README.cs.md`, `profiles/README.cs.md`) get an English
   original; the Czech version stays only as a translation, following the rules of the kit.

### 6. Scope of the Catalogue in This Issue

1. A manifest (without `instructions.md`) for every item of the source material, so the catalogue
   is complete and an agent can search it.
2. Full `instructions.md` for Pre-mortem and for the modules used by the profile `ai-innovation`.
   For licensed items (ISO 21502, PRINCE2) only the description, the source and how to obtain it.

## Open Questions (Decide with the Author Before the Implementation)

1. **Two meanings of `profiles/`**: share the directory for company customization and for
   composing methodologies (for example a field `kind` in the manifest), or move composed profiles
   to another directory? The implementation proposes a variant and waits for approval.
2. The group level in the module path (`techniques/risk-management/pre-mortem` vs.
   `techniques/pre-mortem`).
3. Which profile files (`lifecycle`, `gates`, `governance`, `roles`) belong to the first version.

## Decisions

The author left the open questions to the implementation (2026-12-17). Decided as follows:

1. **Composed profiles go to a new top-level directory `project-profiles/<id>/`.** `profiles/`
   came with the initial scaffold of the kit (spec 003) as the profile of an **organisation** that
   forks the kit: `profiles/<org>/identity.yml`, organisation principles in
   `profiles/<org>/principles/`, extra initiation questions. `agents/pm.md` selects at most one
   profile from `profiles/` by the organisation and never merges profiles. A composed project
   profile is a different thing (it is chosen per project and composes modules), so sharing the
   directory would break this rule. `profiles/` stays for organisations and is described as
   "organisation profile"; the new term is "project profile".
2. **Flat module path `body-of-knowledge/<type>/<id>/`** (for example `techniques/pre-mortem/`),
   where `<type>` is the plural of the manifest `type`. The group of the draft (`risk-management`)
   is the manifest field `category`, so a module is found by one rule and a test checks that the
   path matches `type` and `id`. Every `id` is unique across the whole catalogue.
3. **First version of a project profile: `manifest.json`, `README.md` and `lifecycle.json`.**
   `lifecycle.json` holds the phases of the profile and the decision gates between them (one
   contract, because a gate exists only between two phases). `governance.json` and `roles.json`
   are left out: the roles of a project are named in the Charter, and their assignment is the
   output of the technique RACI. They can be added later with their own contract.
4. **Additional decisions of the implementation:**
   - The manifest field `status` is `catalogued` (manifest only) or `documented` (with
     `instructions.md`); `instructions.md` is required only for `documented` modules.
   - Items named only in the overview by management approach get a category: Scrumban ->
     approach, Crystal -> methodology. The PMBOK Guide, named in the note to the standards, is a
     standard module.
   - The Charter names the profile in the optional front-matter field `project_profile`.

## Closing Note

- Implemented in spec-kit-pm `main` 7f49950 (commits c473fa6 and 7f49950 on top of the drafts
  b1e885e); spec-kit-pm-dev points the submodule to it.
- Acceptance: [acceptance-001.md](../../testing/acceptance-001.md), round 1 CONDITIONAL, round 2
  PASS.
- Deviation from the [Procedure](#procedure): by decision of the author, the branch was merged
  into `main` of spec-kit-pm directly, not through a pull request.
- Gaps found outside this issue: #2, #3, #4, #5, #6.
- Still open: the issue for `portunix specpm` (Out of Scope) is not created yet; the remote
  branch `feature/001-pm-body-of-knowledge` of spec-kit-pm was not deleted.

## Out of Scope

- The implementation in `portunix specpm` (Go, Portunix repository). The kit is the canonical
  source; a separate issue for Portunix is created once the structure is approved.
- Copying the content of licensed sources.

## Procedure

1. The work is done in the submodule `submodule/spec-kit-pm`, on its own branch of the
   spec-kit-pm repository, and ends with a pull request to spec-kit-pm.
2. The manual drafts are the starting point: adapt, complete or replace them, do not drop them
   without a replacement.
3. After the merge in spec-kit-pm, the new submodule pointer is committed in spec-kit-pm-dev.

## Acceptance Criteria

1. `body-of-knowledge/` exists, with a manifest for every item of the source material and with the
   full example module Pre-mortem.
2. The example profile `ai-innovation` exists and composes modules by `id`, without copying content.
3. The module and profile manifests have a JSON Schema in `contracts/`, and tests validate them.
4. A test detects a profile that refers to a module that does not exist.
5. No module contains copied text of a licensed source; licensed modules name the source, the
   license and how to obtain it.
6. `uv run specpm init` also installs `body-of-knowledge/` (test in `tests/test_cli.py`).
7. `README.md`, `CLAUDE.md` of the kit and `README.cs.md` describe the body of knowledge and the
   profiles; markdownlint passes.
8. The open questions are decided and the decisions are written in this file.

## Testing

- `uv run pytest` in `submodule/spec-kit-pm` (validation of manifests against the schemas,
  resolution of profile references, CLI installation)
- `markdownlint-cli2` on the changed Markdown files
- Manual test: the PM agent in a trial project with the profile `ai-innovation` finds and uses
  Pre-mortem
- Acceptance protocol `docs/testing/acceptance-001.md` following
  [TESTING_METHODOLOGY.md](../../contributing/TESTING_METHODOLOGY.md)

## Source Material

### Author's Proposals

The spec kit should not be a collection of downloaded information, because some information is
under a paid license. It should be a tool that contains the basic information on how to decide,
how to manage a project and how to secure or download the relevant sources, without breaking
licenses.

### Architecture Proposal by ChatGPT

The main idea is composition instead of inheritance. A project does not have to be managed only by
PRINCE2 or Scrum. Its profile decides which components it uses.

I propose this architecture as an own modular system, not as an existing standard. I use JSON on
purpose for machine-readable definitions and Markdown for instructions to AI agents and people. I
would also version the single modules independently, so that the knowledge base can grow step by
step without changing the whole framework.

### Basic Differences

| Category | Question it answers |
| -------- | ------------------- |
| Standard | Which requirements and principles should we respect? |
| Methodology | How exactly do we manage the project? |
| Framework | Which structure do we use and adapt? |
| Approach | In which way do we approach the project? |
| Technique | How do we do a specific activity? |
| Tool | With what do we do the activity? |

### Project Management Standards

Standards define generally accepted principles, recommendations or requirements. They do not have
to define a specific procedure for running a project.

| Standard | Focus |
| -------- | ----- |
| ISO 21500 | Context and concepts of project management |
| ISO 21502 | Guidance on project management |
| ISO 21503 | Programme management |
| ISO 21504 | Portfolio management |
| ISO 21505 | Governance of projects, programmes and portfolios |
| PMI – The Standard for Project Management | Principles of project management |
| IPMA ICB4 | Competence standard for project managers |

The PMBOK Guide is mainly a guide to the knowledge of project management, not a specific
methodology.

### Methodologies and Complete Methods

A methodology usually defines processes, roles, responsibilities, documentation and the way
decisions are made.

| Methodology / method | Focus |
| -------------------- | ----- |
| PRINCE2 | Complete project management |
| PRINCE2 Agile | Project management with agile delivery |
| DSDM | Agile project management |
| Extreme Programming (XP) | Software development |
| Feature-Driven Development | Development driven by features |
| CRISP-DM | Data and ML projects |
| TDSP | Delivery of data projects |
| Six Sigma / DMAIC | Process improvement |

### Frameworks

A framework gives a basic structure, rules and constraints, but leaves room for an own
implementation.

| Framework | Focus |
| --------- | ----- |
| Scrum | Iterative delivery of complex products |
| SAFe | Agile management of large organizations |
| LeSS | Scaling Scrum |
| Nexus | Coordination of Scrum teams |
| Scrum@Scale | Connecting agile teams |
| Disciplined Agile | Choosing a suitable way of working |
| Stage-Gate | Stages and decision gates |
| Cynefin | Decisions by the nature of the problem |
| OKR | Management of objectives and results |
| MSP | Programme management |
| MoP | Portfolio management |

### Approaches, Philosophies and Process Models

They define the basic way of thinking and of organizing work.

| Approach | Principle |
| -------- | --------- |
| Waterfall | Sequential delivery |
| Agile | Adaptive delivery |
| Lean | Maximum value, less waste |
| Hybrid | Combination of different approaches |
| Lean Startup | Experimental validation of hypotheses |
| Design Thinking | Focus on the needs of the user |
| Kanban | Optimizing the flow of work |
| Copy & Adapt | Taking over and adapting a solution |
| Effectuation | Using the available means |
| Discovery-Driven Planning | Validating assumptions |

### Project Management Techniques

Techniques solve specific partial tasks and can be used across methodologies.

| Technique | Purpose |
| --------- | ------- |
| WBS | Breakdown of the project |
| RACI | Assignment of responsibilities |
| CPM | Critical path analysis |
| CCPM | Critical chain and buffer management |
| PERT | Estimating duration |
| EVM | Measuring project performance |
| SWOT | Strategic analysis |
| Pre-mortem | Identifying risks |
| MoSCoW | Prioritization |
| PDCA | Continuous improvement |
| Monte Carlo | Probabilistic risk analysis |
| Delphi | Expert estimation |
| Planning Poker | Effort estimation |
| Rapid Prototyping | Fast validation of solutions |

### Overview by Management Approach

A second view of the same methods: instead of by category (standard, methodology, framework) it
sorts them by the approach to managing the project.

#### Agile (Adaptive) Project Management

Suitable where the exact form of the result is not known at the start and the team must react to
new findings.

| Method / framework | Principle |
| ------------------ | --------- |
| Scrum | Short development cycles, sprints |
| Kanban | Smooth flow of work and limited work in progress |
| Extreme Programming (XP) | Focus on the quality of software development |
| Lean | Less waste and more value |
| Scrumban | Combination of Scrum and Kanban |
| Crystal | Adapting the way of working to the size and character of the team |
| DSDM | Iterative delivery with fixed time and budget |
| Feature-Driven Development | Development driven by single features |

#### Innovative and Experimental Approaches

These approaches are interesting mainly for AI projects, research and development of new products.
Not all of them are separate project management methodologies.

| Method / framework | Principle |
| ------------------ | --------- |
| Design Thinking | Finding solutions for real needs of the user |
| Lean Startup | Build – Measure – Learn |
| Discovery-Driven Planning | Planning based on validating assumptions |
| CRISP-DM | Lifecycle of data and ML projects |
| TDSP | Team process for delivering data projects |
| Cynefin | Choosing the approach by the complexity of the problem |
| Effectuation | From the available means to reachable goals |
| Rapid Prototyping | Fast creation and validation of prototypes |
