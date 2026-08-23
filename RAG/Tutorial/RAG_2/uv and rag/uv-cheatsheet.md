# uv — the cheatsheet

> An extremely fast Python package and project manager, written in Rust.
> One tool that replaces **pip + venv + pyenv + pipx + pip-tools + Poetry**.

Install (Windows):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Part 1 — Why uv exists

A 25-year argument about one question: **"what exactly is installed?"**

| Era | What happened | What stayed broken |
|---|---|---|
| 1998–2007 | `distutils`, `setup.py`, `easy_install`, eggs | No uninstall. Barely any dependency metadata. |
| **2008** | **pip** + **virtualenv** | Isolation solved for good. But `requirements.txt` is a *wishlist*, not a record — no lock, no hashes, no transitive pinning. |
| 2012 | PEP 405 → `venv` enters the stdlib (3.3) | Isolation standardised; resolution didn't. |
| 2016 | **pipenv** — `Pipfile` + `Pipfile.lock` | First mainstream lockfile. Slow enough that people opted out. |
| 2017–2018 | PEP 518 → `pyproject.toml`; **Poetry** | Right model, own resolver, own metadata dialect, still slow. |
| 2020 | pip gains a real backtracking resolver | Finally *correct*. Now visibly slow. |
| **2021** | **PEP 621** — the standard `[project]` table | The shared foundation uv builds on. |
| 2021 | conda → **mamba** (C++ solver) | Proof a native-code solver is ~10× faster. |
| 2022–23 | Astral founded; **Ruff** ships | Proof people will switch tools *for speed alone*. |
| **Feb 2024** | **uv 0.1** — "drop-in replacement for pip and pip-tools" | Deliberately narrow: `uv pip`, `uv venv`. Low switching cost. |
| **Aug 2024** | **uv 0.3** — project management | `uv init/add/sync/run/lock`, `uv.lock`, managed Pythons, `uv tool`, PEP 723. **uv becomes "Cargo for Python."** |
| 2025 → | `uv format`, broad adoption | The default choice for new Python projects. |

### Why it's actually fast

Not just "it's Rust" — four separate things:

1. **Rust**, and no Python interpreter startup tax on every invocation.
2. A **global content-addressed cache** that hardlinks into each `.venv`. The second
   install of a package costs near-zero time *and* near-zero disk. Ten projects using
   `numpy` store one copy.
3. **PubGrub** resolution — fast backtracking with readable conflict errors.
4. **Parallel metadata fetch** (PEP 658/691) — reads wheel metadata *without downloading
   the wheel*.

---

## Part 2 — The mental model

### The four files

| File | Owned by | Contains | Commit? |
|---|---|---|---|
| `pyproject.toml` | **You** (via `uv add` or by hand) | *Declared intent* — loose ranges | ✅ |
| `uv.lock` | **uv**, never hand-edit | *Resolved reality* — exact versions + hashes, every platform | ✅ |
| `.python-version` | `uv python pin` | Which interpreter | ✅ |
| `.venv/` | **uv**, disposable | The materialized environment | ❌ **never** |

**Intent vs. reality.** `pyproject.toml` says `requests>=2.32`. `uv.lock` says
`requests==2.34.2` with a SHA-256, for Windows *and* macOS *and* Linux. The first is what
you want; the second is what you got, and it's reproducible on any machine.

### Two rules that matter more than any command

**1. Never activate anything.** No `Activate.ps1`, no `source .venv/bin/activate`. Prefix
with `uv run` instead — it re-checks the env against the lock before *every* command.
Activation is state you can forget; `uv run` cannot drift.

**2. `uv sync` is declarative and destructive on purpose.** It makes `.venv` *exactly*
match `uv.lock`, so it will uninstall anything you added by hand:

```
$ uv pip install tabulate
 + tabulate==0.10.0
$ uv sync
 - tabulate==0.10.0      # gone. the lockfile won.
```

That's the feature. **Never `pip install` into a uv project** — use `uv add`.

### `.venv` is a build artifact

Delete it whenever it misbehaves. `uv sync` rebuilds it from the lock in seconds, with no
re-download (that global cache again).

```powershell
Remove-Item -Recurse -Force .venv
uv sync
```

---

## Part 3 — Commands

### The five that cover 95% of the work

```powershell
uv init      # start a project
uv add       # need a package
uv sync      # make .venv match the lock exactly
uv run       # run anything, without activating
uv lock      # re-resolve, deliberately
```

### Projects

| Command | What it does |
|---|---|
| `uv init myapp` | New project (adopts the first Python it finds — see the gotcha below) |
| `uv init myapp --python 3.12` | **Pin the version explicitly. Do this.** |
| `uv init --app` | Application layout (default) — a `main.py` |
| `uv init --lib` | Library layout — `src/`, `py.typed`, a build backend |
| `uv init --package` | Make it installable / build a wheel; adds `[project.scripts]` |
| `uv init --bare` | `pyproject.toml` and nothing else |
| `uv init --vcs none` | Skip the automatic `git init` |

### Dependencies

| Command | What it does |
|---|---|
| `uv add requests` | Add + resolve + install + lock, in one step |
| `uv add "rich>=13,<14"` | With a version constraint (quote it in PowerShell) |
| `uv add --dev pytest` | Dev-only dependency |
| `uv add --group docs mkdocs` | A named dependency group |
| `uv add --optional viz plotly` | An optional extra for your users |
| `uv add --editable ../mylib` | Local package in editable mode |
| `uv add -r requirements.txt` | Bulk import from a legacy file |
| `uv remove requests` | Remove from `pyproject.toml`, lock *and* env |

### Syncing and locking

| Command | What it does |
|---|---|
| `uv sync` | Make `.venv` exactly match `uv.lock` (includes `dev`) |
| `uv sync --no-dev` | Production / CI / Docker — prunes dev deps |
| `uv sync --group docs` | Include a named group |
| `uv sync --all-groups` | Include every group |
| `uv sync --frozen` | Fail if the lock is stale — **use this in CI** |
| `uv lock` | Re-resolve; does not touch `.venv` |
| `uv lock --upgrade` | Upgrade everything within declared constraints |
| `uv lock --upgrade-package langchain` | Upgrade exactly one package |
| `uv lock --check` | Verify the lock is current |

### Running

| Command | What it does |
|---|---|
| `uv run main.py` | Run a file in the project env |
| `uv run python -c "..."` | Arbitrary Python |
| `uv run pytest` | Any installed entry point |
| `uv run jupyter lab` | Notebooks, no activation |
| `uv run --with pandas python` | Add a package for this one command only |
| `uv run --isolated --no-project ...` | Ignore the project entirely |

### Python versions (replaces pyenv)

| Command | What it does |
|---|---|
| `uv python list` | Every Python uv can see or fetch |
| `uv python install 3.12` | Download a standalone build (no admin needed) |
| `uv python pin 3.12` | Write `.python-version` |
| `uv python find` | Which interpreter would be used here |
| `uv python uninstall 3.12` | Remove a uv-managed build |

### Tools (replaces pipx)

| Command | What it does |
|---|---|
| `uvx ruff check .` | Run a tool **ephemerally** — installs nothing |
| `uv tool install ruff` | Install persistently, onto your PATH |
| `uv tool list` | What's installed |
| `uv tool upgrade --all` | Upgrade everything |
| `uv tool uninstall ruff` | Remove it |

**The distinction students get wrong:**

| | Command | Lands in |
|---|---|---|
| A **library** your code imports | `uv add ruff` | this project's `.venv` + lockfile |
| A **tool** you run at a shell | `uv tool install ruff` | its own isolated env, on PATH |

`uvx` is shorthand for `uv tool run`.

### Single-file scripts (PEP 723) ★

The best trick uv has. Dependencies declared *inside* the `.py` file:

```powershell
uv init --script analyze.py --python 3.12
uv add --script analyze.py httpx rich
uv run analyze.py
```

which writes, and then reads, this header:

```python
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "httpx>=0.27",
#     "rich>=13.0",
# ]
# ///

import httpx
from rich import print
print(httpx.get("https://pypi.org/pypi/uv/json").json()["info"]["version"])
```

**One file. No venv, no requirements.txt, no install step.** Send it to anyone with uv
and it runs.

### The pip-compatible interface (the migration on-ramp)

| Command | Replaces |
|---|---|
| `uv venv` | `python -m venv` |
| `uv pip install -r requirements.txt` | `pip install -r ...` |
| `uv pip compile requirements.in -o requirements.txt` | `pip-compile` |
| `uv pip sync requirements.txt` | `pip-sync` |
| `uv pip list` / `uv pip freeze` | `pip list` / `pip freeze` |

⚠️ **`uv pip install` does not touch `pyproject.toml` or `uv.lock`.** It's the old model
with a fast engine — an on-ramp for legacy repos, not the destination. In a real uv
project, use `uv add`.

### Inspecting

| Command | What it does |
|---|---|
| `uv tree` | The full dependency graph |
| `uv tree --depth 1` | Direct dependencies only |
| `uv tree --invert --package certifi` | **"Why is this installed?"** |
| `uv tree --outdated` | What has newer releases |
| `uv export --format requirements-txt` | Emit a `requirements.txt` for legacy tooling |

### Everything else

| Command | What it does |
|---|---|
| `uv build` | Build a wheel + sdist into `dist/`. **Needs a packaged project** — see below |
| `uv publish` | Upload to PyPI |
| `uv version --bump minor` | Bump the project version |
| `uv format` | Format the project (Ruff's formatter, built in) |
| `uv cache dir` / `clean` / `prune` | Manage the global cache |
| `uv self update` | Update uv itself |

### Applications vs. packages — why `uv build` fails

`uv init --app` (the default) writes **no `[build-system]`**. It's a project you *run*,
not one you distribute. `uv build` then falls back to setuptools' flat-layout
auto-discovery, which only succeeds when the folder contains exactly one top-level
module — and dies as soon as there are two:

```
error: Multiple top-level modules discovered in a flat-layout: ['analyze', 'main'].
```

`uv init --package` writes a real `[build-system]` (the `uv_build` backend) with a
`src/` layout, and builds reliably no matter what else is in the folder.

| | `--app` (default) | `--package` |
|---|---|---|
| Layout | `main.py` at the root | `src/<name>/__init__.py` |
| `[build-system]` | none | `uv_build` |
| `uv run` | ✅ | ✅ |
| `uv build` | fragile — setuptools autodiscovery | ✅ reliable |

> **Applications are for running; packages are for distributing.** Choose `--package` at
> `init` time if you intend to publish. And keep standalone PEP 723 scripts *outside* a
> project folder — a stray `analyze.py` is exactly what triggers the error above.

---

## Part 4 — uv in VS Code

### The interpreter gotcha

**VS Code auto-discovers a `.venv` only at the workspace root.** If your project lives in
a subfolder, `Python: Select Interpreter` will not offer it.

Three ways out:

1. Open the project folder directly as the workspace (simplest).
2. `Ctrl+Shift+P` → *Python: Select Interpreter* → **Enter interpreter path…** →
   `.venv\Scripts\python.exe`.
3. For notebooks, register a named kernel — see below.

### Notebook kernels

Register a subfolder venv once, from inside it, and it appears in the kernel picker
forever:

```powershell
uv run python -m ipykernel install --user --name module2-rag --display-name "Module 2 - RAG (uv 3.11)"
```

Using `uv run` is what guarantees the *uv* environment gets registered.

```powershell
uv run python -m jupyter kernelspec list          # what's registered
uv run python -m jupyter kernelspec uninstall X   # remove one
```

Kernel picker looks stale? `Ctrl+Shift+P` → **Developer: Reload Window**.

### Terminal notes (Windows)

**Deactivate everything before using uv.** Your prompt should show a bare path — no
`(base)`, no `(some-venv)`. Two distinct failures come from a still-active environment:

| Symptom | Cause | Fix |
|---|---|---|
| `uvx` dies with `SyntaxError: Non-UTF-8 code … .exe` | A **conda env is active**; conda's Python sits ahead of uv's on `PATH` and hijacks the console-script launcher | `conda deactivate` (clearing `PYTHONPATH` does *not* help) |
| `uv pip install` reports a venv in a totally different project | A **virtualenv is active**; `uv pip` follows `$VIRTUAL_ENV` over your current directory | `deactivate`, or pass `--python <path>\.venv` |

```powershell
conda deactivate      # repeat until (base) is gone
deactivate            # if a venv is also active
$env:VIRTUAL_ENV      # must print nothing
```

> Only the **`uv pip`** family follows activation. `uv add`, `uv sync` and `uv run`
> always follow the project — another reason to prefer them.

Also: quote version constraints — `uv add "rich>=13"`, since a bare `>` is a redirect in
PowerShell.

---

## Common mistakes

| Mistake | Why it hurts | Do instead |
|---|---|---|
| `pip install X` in a uv project | The next `uv sync` silently removes it | `uv add X` |
| Committing `.venv/` | Huge, platform-specific, pointless | Gitignore it; commit `uv.lock` |
| Gitignoring `uv.lock` | Throws away reproducibility — the whole point | Commit it |
| Hand-editing `uv.lock` | It's generated; edits get overwritten | Edit `pyproject.toml`, then `uv lock` |
| `uv init` with no `--python` | Adopts whatever's first on PATH (often an old Anaconda) | `uv init x --python 3.12` |
| Activating the venv | Works, but drifts — you'll use the wrong one eventually | `uv run …` |
| `uv add` for a CLI tool | Pollutes the project env | `uv tool install` |

---

## The one-sentence version

> **`pyproject.toml` is what you want, `uv.lock` is what you got, `.venv` is disposable,
> and you never activate anything.**

---

## Further reading

- Docs — <https://docs.astral.sh/uv/>
- Source — <https://github.com/astral-sh/uv>
- PEP 723, inline script metadata — <https://peps.python.org/pep-0723/>
- PEP 621, project metadata — <https://peps.python.org/pep-0621/>
