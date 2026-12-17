# Contributing Documentation

This directory contains the guidelines for contributing to spec-kit-pm-dev.
The instructions for AI agents are in [AGENTS.md](../../AGENTS.md); they link to the
documents below.

## Multilingual Team Communication

### Official Project Language

- **English** is the primary language for all project communication
- Code, comments, documentation, and commit messages must be in English
- Use simple, clear English to accommodate non-native speakers
- Avoid idioms, colloquialisms, and culture-specific references

### Communication Best Practices

- Use AI-powered translation tools (DeepL, Google Translate) when needed
- Leverage asynchronous communication to accommodate different time zones
- Foster open communication with regular check-ins for clarification
- Be patient and respectful of language barriers and cultural differences

### Documentation Standards

- All technical documentation in English
- Use clear, concise language with simple sentence structures
- Provide examples and visual aids when possible
- Maintain consistent terminology throughout the project (see [Terminology](TERMINOLOGY.md))
- Translations for team members follow the [Translation Workflow](TRANSLATION-WORKFLOW.md)

## Team Initials Assignment and Collision Resolution

Team members are assigned unique initials for identification purposes (for example in
`TODO:NNN XX: description`, see [TODO Guidelines](TODO-GUIDELINES.md)).
When multiple members have the same initials (e.g., John Smith = JS), collision resolution is applied
by adding additional characters from the surname (e.g., John Smith = JSm if JS is already taken).

## Available Guidelines

### Workflow

- [Issue Development Methodology](ISSUE-DEVELOPMENT-METHODOLOGY.md) - phases of issue work,
  from planning to the merge
- [Issue Management](ISSUE-MANAGEMENT.md) - where issues live and how they are numbered
- [Git Workflow](GIT-WORKFLOW.md) - branch naming, commit messages, branch changes
- [GitHub Workflow](GITHUB-WORKFLOW.md) - publishing to GitHub
- [Bug Reporting](BUG-REPORTING.md) - how to report a bug
- [TODO Guidelines](TODO-GUIDELINES.md) - format and numbering of TODO comments

### Testing

- [Testing Methodology](TESTING_METHODOLOGY.md) - test levels, test runs, acceptance protocols
- Language-specific testing: [C++](TESTING-CPP.md), [Go](TESTING-GO.md), [Java](TESTING-JAVA.md),
  [Python](TESTING-PYTHON.md)

### Code and Documents

- Code style: [C++](CODE-STYLE-CPP.md), [Go](CODE-STYLE-GO.md), [Java](CODE-STYLE-JAVA.md),
  [Python](CODE-STYLE-PYTHON.md)
- [Naming Conventions](NAMING-CONVENTIONS.md) - file and identifier naming
- [Markdown Style](MARKDOWN-STYLE.md) - formatting rules for all Markdown files (headings, lists,
  tables, code blocks) and the markdownlint setup
- [PDF Generation Workflow](PDF-GENERATION-WORKFLOW.md) - generating PDFs from Markdown with pandoc
- [.gitignore Guide](GITIGNORE.md) - what the `.gitignore` covers and why
- [Terminology](TERMINOLOGY.md) - shared terms of the project

### Tools and AI Assistants

- [AI Assistants](AI-ASSISTANTS.md) - working with AI assistants
- [Tools Recommendations](TOOLS-RECOMMENDATIONS.md) - recommended development tools
- [Translation Workflow](TRANSLATION-WORKFLOW.md) - translations for team members in `.translated/`
