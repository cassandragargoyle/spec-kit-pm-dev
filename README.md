# spec-kit-pm-dev

## Project Information

- **GitHub Repository**: <https://github.com/CassandraGargoyle/spec-kit-pm-dev>
- **Project Name**: spec-kit-pm-dev
- **Issue Tracking**: `github` (see [docs/contributing/ISSUE-MANAGEMENT.md](docs/contributing/ISSUE-MANAGEMENT.md))

## Getting Started

Development project for [spec-kit-pm](https://github.com/CassandraGargoyle/spec-kit-pm).
The developed project is the git submodule `submodule/spec-kit-pm`:

```bash
git clone --recurse-submodules https://github.com/CassandraGargoyle/spec-kit-pm-dev.git
# In an existing clone:
git submodule update --init
```

Prepare the development environment (prerequisites, Portunix, uv, git hooks):

```bash
make setup                 # or: uv run scripts/setup-env.py
make setup ARGS=--check    # show the state, change nothing
```

## Documentation

See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/contributing/](docs/contributing/) for
development guidelines; changes are recorded in [CHANGELOG.md](CHANGELOG.md).

## License

MIT (CassandraGargoyle Community Project) - see [LICENSE](LICENSE).
