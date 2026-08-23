# `uv` — live demo runbook

Instructor script. Students **watch**; they do not follow along. Everything runs in
**PowerShell** inside the **VS Code integrated terminal**.

Total ~85 min. Each act is self-contained — if you run short, drop Acts 5, 6 or 7
(marked *optional*) without breaking the arc.

| Part | Content | Time | Terminal? |
|---|---|---|---|
| 1 | History — why uv exists | 15 min | no |
| 2 | Fundamentals — the mental model | 10 min | no |
| 3 | Command tour — Acts 1–8 | 45 min | yes |
| 4 | VS Code mechanics | 15 min | yes |

---

## Pre-flight (do this the day before, not five minutes before)

```powershell
cd "C:\Users\Lucifer\python_workspace\coding_ninja\uv-lesson"
.\reset-demo.ps1 -PreWarm -RemoveTools
```

`-PreWarm` matters more than it sounds. It pre-installs Python 3.12 and fills the uv
cache, so on stage `uv add` completes in **~1 second** instead of pausing on a 20 MB
Python download. You still get to make the speed point — you just don't get to make it
while everyone watches a progress bar.

Then, in VS Code:

- [ ] Open the **`coding_ninja` folder** as the workspace root (not a module subfolder —
      Act 8 and Part 4 depend on this).
- [ ] `Ctrl+,` → set `terminal.integrated.fontSize` to **16–18**, `editor.fontSize` to **16**.
- [ ] **Turn off Copilot inline suggestions** — `Ctrl+Shift+P` →
      *"GitHub Copilot: Disable Completions"*. Ghost text appearing mid-command is the
      single most confusing thing you can do to a room watching you type.
- [ ] Expand the Explorer to `uv-lesson/demo/` and **leave it visible**. The whole demo
      depends on students watching files appear.
- [ ] Confirm the terminal is **PowerShell**.
- [ ] **Nothing may be activated — no conda env, no virtualenv.** This is the single
      most likely thing to break the demo, and it breaks it in two different ways.
      Your prompt must show a bare path, with no `(base)` or `(module1-prompt-engg)`
      prefix:

      ```powershell
      conda deactivate        # repeat until (base) disappears
      deactivate              # if a venv is also active
      $env:VIRTUAL_ENV        # must print nothing
      ```

      **Why it matters — both failures are confirmed on this machine:**

      1. **An active conda env breaks `uvx` entirely** (Act 3). Conda puts its own
         Python first on `PATH`, which hijacks uv's console-script launchers:
         `SyntaxError: Non-UTF-8 code starting with '\x8d' in ... cowsay.exe`.
         `conda deactivate` fixes it instantly. Removing `PYTHONPATH` does *not*.
      2. **An active virtualenv silently redirects `uv pip`** (Act 1, Step 9). It sets
         `$VIRTUAL_ENV`, and `uv pip` follows that in preference to the directory you
         are standing in — so the demo would operate on someone else's environment
         while appearing to work. Note `uv add`, `uv sync` and `uv run` are *not*
         affected; they follow the project. Only the `uv pip` family follows activation.
- [ ] `uv --version` → expect `0.9.21` or newer.
- [ ] Close every other editor tab.

**Layout:** Explorer docked left, terminal docked **bottom** (not right — you want the
terminal wide enough for `uv tree` output). Roughly 60% editor / 40% terminal.

---

## Part 1 — History (15 min, slides / handout, no terminal)

Open the *History* section of [uv-cheatsheet.md](uv-cheatsheet.md), or the published
handout, and walk the timeline.

**The through-line to keep repeating:** *this is a 25-year argument about one question —
"what exactly is installed?"* Every tool below is an attempt to answer it, and every one
answered it a bit better and a bit slower, until someone rewrote the answer in Rust.

Beats to hit:

1. **2008, pip + virtualenv.** Isolation gets solved and stays solved. Resolution does
   not. `requirements.txt` is a *wishlist*, not a record — `langchain>=0.3` means a
   different thing on a different machine on a different day.
2. **2016–2018, pipenv and Poetry.** Both correctly diagnose the problem: you need a
   lockfile. Both are slow enough that people opt out. *Ask the room: who has waited more
   than a minute for a dependency resolve?* Every hand goes up.
3. **2020, pip gets a real backtracking resolver.** Now it's correct *and* slow. The
   problem is no longer "we don't know how" — it's the implementation.
4. **2023, Ruff.** Charlie Marsh ships a Rust linter that is 10–100× faster than flake8.
   This is the hinge of the whole story: it proves people will switch tools *for speed
   alone*, if the speed difference is large enough to change how you work.
5. **Feb 2024, uv 0.1.** Deliberately unambitious — "a drop-in replacement for pip and
   pip-tools." Just `uv pip install` and `uv venv`. Low switching cost on purpose.
6. **Aug 2024, uv 0.3.** The real arrival: `uv init/add/sync/run/lock`, a real `uv.lock`,
   managed Python versions, `uv tool`, PEP 723 scripts. **This is where uv became "Cargo
   for Python."**

Then the four reasons it's fast — insist it is *not* just "it's Rust":

1. Rust, and no Python interpreter startup tax per invocation.
2. A **global content-addressed cache** that hardlinks into each `.venv`. The second
   install of a package costs near-zero time *and* near-zero disk. Ten projects using
   `numpy` store it once.
3. **PubGrub** resolution — fast backtracking with genuinely readable conflict errors.
4. Parallel metadata fetch (PEP 658/691): it reads wheel metadata **without downloading
   the wheel**.

> Reason 2 is the one students underestimate. Come back to it in Act 1 when `uv sync`
> rebuilds a deleted `.venv` in under 3 seconds having downloaded nothing.

---

## Part 2 — Fundamentals (10 min, editor, no commands yet)

Draw this table on screen before running anything. Everything in Part 3 is just these
four files changing.

| File | Owned by | Contains | Commit? |
|---|---|---|---|
| `pyproject.toml` | **You** (via `uv add` or by hand) | *Declared intent* — loose ranges | Yes |
| `uv.lock` | **uv**, never hand-edited | *Resolved reality* — exact versions + hashes, every platform | Yes |
| `.python-version` | `uv python pin` | Which interpreter | Yes |
| `.venv/` | **uv**, disposable | The materialized environment | **Never** |

**Intent vs. reality is the whole idea.** `pyproject.toml` says `requests>=2.32`.
`uv.lock` says `requests==2.34.2` with a SHA-256, for Windows and macOS and Linux.
The first is what you *want*; the second is what you *got*, and it's reproducible.

Then the two mental shifts that matter more than any command:

**1. You never activate anything.** No `.\.venv\Scripts\Activate.ps1`. `uv run` checks
the env against the lock before *every* command. Activation is state you can forget to
do, forget you did, or do in the wrong terminal; `uv run` is stateless and cannot drift.

**2. `uv sync` is declarative, and destructive on purpose.** It makes `.venv` *exactly*
match `uv.lock` — which means it will happily uninstall whatever you `pip install`ed by
hand. That's the feature, not a bug. It's why [`README-uv.md`](../README-uv.md) tells
you never to `pip install` into these envs. You'll prove this live in Act 1, Step 9.

---

## Part 3 — The command tour (45 min)

```powershell
cd "C:\Users\Lucifer\python_workspace\coding_ninja\uv-lesson\demo"
```

Keep `uv-lesson/demo/` visible in the Explorer for the whole of this part.

---

### Act 1 — A project from nothing (12 min)

**Step 1 — create it.**

```powershell
uv init demo-app --app --vcs none --python 3.12
cd demo-app
```

> **Do not omit `--python 3.12`.** Without it, uv adopts whatever Python it finds first,
> which on this machine is **Anaconda's 3.7.7** — you'd get `requires-python = ">=3.7"`
> and a very confusing rest-of-demo. `--vcs none` just suppresses the automatic
> `git init` so the Explorer stays uncluttered.

**Point at the Explorer.** Four files appeared: `pyproject.toml`, `.python-version`,
`main.py`, `README.md`. **No `.venv` yet, and no `uv.lock` yet.** Say that out loud —
it sets up the next step.

Open `pyproject.toml` in the editor. Eight lines, `dependencies = []`. That's a whole
Python project.

**Step 2 — add a dependency. This is the money shot.**

Have the Explorer visible. Type it, then pause before hitting Enter and tell them to
watch the file tree.

```powershell
uv add requests
```

```
Resolved 6 packages in 59ms
Prepared 1 package in 318ms
Installed 5 packages in 287ms
 + certifi==2026.7.22
 + charset-normalizer==3.5.1
 + idna==3.18
 + requests==2.34.2
 + urllib3==2.7.0
```

**~1 second, and `.venv/` and `uv.lock` both materialize in the Explorer while they
watch.** Three things to say, in this order:

- One command did four jobs: created the venv, resolved, installed, *and* recorded.
- You asked for one package and got five — that's the transitive closure, now pinned.
- Nobody activated anything.

Open `pyproject.toml` again: `dependencies = ["requests>=2.34.2"]`. Then open `uv.lock`
and scroll — exact versions, URLs, SHA-256 hashes. **Intent vs. reality, on screen.**

**Step 3 — dev dependencies and groups.**

```powershell
uv add "rich>=13"
uv add --dev pytest
uv add --group docs mkdocs
```

Show the resulting `[dependency-groups]` table. Explain: `dev` ships to nobody, `docs`
only matters when building docs, and `[project.dependencies]` is what your users get.

**Step 4 — run things.**

```powershell
uv run main.py
uv run python -c "import requests, sys; print(sys.version.split()[0], requests.__version__)"
uv run pytest --version
```

`3.12.12` — **not** the 3.7 Anaconda Python that `python` alone would give you. Prove it:

```powershell
python --version      # 3.7.7  -- the ambient mess
uv run python -V      # 3.12.12 -- the project's actual interpreter
```

That contrast lands hard. It's the single best argument for `uv run`.

**Step 5 — inspect the graph.**

```powershell
uv tree
uv tree --depth 1
uv tree --invert --package certifi
```

`--invert` answers the question everyone eventually has: *"why is this even installed?"*
`certifi` is there because `requests` wants it.

**Step 6 — remove.**

```powershell
uv remove rich
```

`pyproject.toml` **and** `uv.lock` **and** `.venv` all update together. Contrast: `pip
uninstall` would leave the requirements file lying about what you have.

**Step 7 — upgrade one thing.**

```powershell
uv lock --upgrade-package requests
```

`lock` re-resolves without touching the env. Sync applies it. Two separate steps on purpose.

**Step 8 — the venv is disposable.** This is the second-best moment in the demo.

```powershell
Remove-Item -Recurse -Force .venv
uv run python -V
```

Deleting `.venv` is *safe*. `uv run` notices it's gone, rebuilds it from the lock, and
runs your command — no re-download, because of the global cache. Under 3 seconds.

> Tell them: **`.venv` is a build artifact, not your project.** Broken environment? Delete
> it. That reflex alone will save them hours.

**Step 9 — prove `uv sync` is destructive.** Callback to Part 2.

```powershell
uv pip install tabulate     # the "wrong" way, on purpose
uv pip list | Select-String tabulate
uv sync
uv pip list | Select-String tabulate
```

```
Resolved 27 packages in 3ms
Uninstalled 1 package in 7ms
 - tabulate==0.10.0
```

The last command prints nothing. **`tabulate` is gone.** The lockfile won. This is
exactly the failure mode `README-uv.md` warns about, and now they've seen it happen.

Also worth showing — `sync` flags control which groups you get:

```powershell
uv sync --group docs     # add the docs group
uv sync --all-groups     # everything
uv sync --no-dev         # prune dev deps -- watch the "-" lines scroll past
```

`--no-dev` is what CI and Docker builds use.

**Step 10 — the escape hatch.**

```powershell
uv export --format requirements-txt --no-hashes -o requirements.txt
Get-Content requirements.txt | Select-Object -First 12
```

For the legacy tool that only speaks `requirements.txt`. Note the `# via` comments
recording *why* each package is present.

---

### Act 2 — Python versions (5 min)

```powershell
uv python list
```

Real output from this machine — point at it:

```
cpython-3.13.11-windows-x86_64-none    <download available>
cpython-3.12.12-windows-x86_64-none    <download available>
cpython-3.11.14-windows-x86_64-none    C:\Users\Lucifer\AppData\Roaming\uv\python\...
cpython-3.10.0-windows-x86_64-none     C:\Users\Lucifer\AppData\Local\Programs\Python\Python310\...
cpython-3.7.7-windows-x86_64-none      C:\Users\Lucifer\anaconda3\python.exe
```

It sees uv-managed builds, your system Pythons, *and* Anaconda — and can fetch any of
the rest. **uv replaces pyenv here.**

```powershell
uv python install 3.13
uv python pin 3.13
Get-Content .python-version
uv sync
uv run python -V
```

The whole environment moved to 3.13 in seconds. Then put it back:

```powershell
uv python pin 3.12
uv sync
```

> The point: uv downloads **standalone** Python builds. It never needs a system Python,
> never asks for admin, and never touches the one your OS depends on.

---

### Act 3 — Tools and `uvx` (5 min)

```powershell
uv tool list        # "No tools installed" -- clean slate
```

**Ephemeral first:**

```powershell
uvx cowsay -t "uv ran me without installing me"
uv tool list        # STILL empty
```

The cow always gets a laugh, and the second `uv tool list` makes the point precisely:
it downloaded, ran, and left nothing behind.

```powershell
uvx ruff check .
```

A linter you don't have installed, run on your code, in about a second.

**Then persistent:**

```powershell
uv tool install ruff==0.16.2
uv tool list
ruff --version              # now on PATH directly, no uvx
uv tool upgrade --all
uv tool uninstall ruff
```

> **If `uvx` errors with `SyntaxError: Non-UTF-8 code … cowsay.exe`**, a conda env is
> active. Run `conda deactivate` and retry. Worth saying out loud if it happens — the
> reason is that conda puts its Python ahead of uv's on `PATH`, which is a small live
> demonstration of exactly the ambient-environment problem uv exists to remove.

**The distinction to nail down** — students confuse these constantly:

| | Command | Where it goes |
|---|---|---|
| A **library** your code imports | `uv add ruff` | into this project's `.venv` + lockfile |
| A **tool** you run at a shell | `uv tool install ruff` | its own isolated env, on your PATH |

`uv tool` is uv absorbing **pipx**.

---

### Act 4 — Single-file scripts, PEP 723 (7 min) ★

*The most memorable act. Don't cut this one.*

Set it up with the question: **"how do you share a 30-line Python script that needs
`requests`?"** Historically: a README, a requirements.txt, and hope. Now:

```powershell
cd ..                                        # back to demo\ -- NOT inside demo-app
uv init --script analyze.py --python 3.12
Get-Content analyze.py
```

> **Step out of `demo-app` first.** A PEP 723 script is a standalone file; it is not part
> of any project. Leaving `analyze.py` inside `demo-app/` gives that project two
> top-level modules, and Act 7's `uv build` then dies with
> *"Multiple top-level modules discovered in a flat-layout: ['analyze', 'main']"*.

```python
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
```

That comment block is **PEP 723**. Dependency metadata living *inside* the `.py` file.

```powershell
uv add --script analyze.py requests rich
Get-Content analyze.py
```

**Point at the file in the editor as it rewrites itself:**

```python
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "requests>=2.34.2",
#     "rich>=15.0.0",
# ]
# ///
```

Now paste a real body into `analyze.py` (there's a ready-made one in
[`snippets/analyze.py`](snippets/analyze.py) — keep it open in a background tab so you
can copy it in without typing):

```powershell
uv run analyze.py
```

It builds an environment on the fly, caches it, and prints a formatted table.

**The line to land it:** *"That's one file. No venv, no requirements.txt, no install
step. Email it to someone with uv and it just runs."* This is the demo students
actually go home and try.

---

### Act 5 — Workspaces, and when *not* to use them (4 min) *optional*

Sketch the concept — one lockfile spanning several packages:

```toml
[tool.uv.workspace]
members = ["packages/*"]
```

Good for a monorepo where the parts share a dependency set.

**Then show the counter-example, which is more valuable.** Open
[`README-uv.md`](../README-uv.md) at the top:

> Each module is its own **independent uv project**... There is no root project and no
> workspace: the modules pin incompatible versions of the same packages, so they cannot
> share an environment.

Module 2 needs `numpy<2` because gensim caps it. Another module wants numpy 2.x. A
workspace resolves to **one** version set — so a workspace here is impossible, not merely
inadvisable.

> Teaching when a feature *doesn't* apply is worth more than teaching the feature.

---

### Act 6 — The pip-compatible interface (4 min) *optional*

For the legacy repo they'll inherit at work:

```powershell
uv venv
uv pip install -r requirements.txt
uv pip compile requirements.in -o requirements.txt
uv pip sync requirements.txt
uv pip list
uv pip freeze
```

Same commands they know, 10–100× faster, **zero migration cost**. This is how uv gets in
the door at a company.

**Two warnings, both important:**

1. `uv pip install` does **not** touch `pyproject.toml` or `uv.lock`. It's the *old*
   model with a fast engine. Mixing it into a real uv project is exactly the Act 1 Step 9
   mistake.
2. It's an on-ramp, not a destination. The goal is `uv add` / `uv sync`.

---

### Act 7 — The long tail (3 min) *optional*

Run these inside `demo-app`:

```powershell
uv version                      # demo-app 0.1.0
uv version --bump minor --dry-run
uv format                       # formats the project (Ruff's formatter, built in)
uv cache dir
uv cache prune                  # remove unused entries
uv self update
```

**Building is a separate demo, and it needs a *package*.** Don't run `uv build` in
`demo-app` — make a new project for it:

```powershell
cd ..
uv init buildable --package --vcs none --python 3.12
cd buildable
uv build                        # -> dist/*.whl and dist/*.tar.gz
```

> **The point worth making.** `uv init --app` (Act 1) writes **no `[build-system]`**, so
> `uv build` falls back to setuptools' flat-layout auto-discovery — which only works when
> the folder happens to contain exactly one top-level module, and fails the moment there
> are two. `uv init --package` writes a real `[build-system]` using the `uv_build`
> backend with a `src/` layout, and builds reliably regardless of what else is lying
> around.
>
> **Applications are for running; packages are for distributing.** Pick `--package` at
> `init` time when you intend to publish.

`uv self update` is a nice closer for this act — the installed version here is
**0.9.21** while PyPI is already on **0.12.5**. Ship rate is part of the story.

---

### Act 8 — The payoff: they've been using uv all along (5 min) ★

*Do not skip this. It converts the whole lesson from abstract to concrete.*

```powershell
cd "C:\Users\Lucifer\python_workspace\coding_ninja\Module 2 - RAG"
```

> **"Everything I just showed you on a toy project — this course runs on it."**

```powershell
uv tree --depth 1
```

90+ direct dependencies. Then open
[`pyproject.toml`](../Module%202%20-%20RAG/pyproject.toml) and **read the comments
aloud** — this is real dependency resolution as a lived experience, not a tutorial:

- **Lines 41–45** — `numpy<2`, because `gensim` caps it, because session 1 uses Word2Vec.
  One teaching notebook constrains the entire module.
- **Lines 50–53** — `pypdf` relaxed from `==6.0.0` to `>=6.1.3` for `llama-index-readers-file`.
- **Lines 73–74** — `pydantic` bumped because `google-genai` 2.x requires `>=2.12.5`.

Then the receipts in [`README-uv.md`](../README-uv.md), *"Pins that were changed during
consolidation"* — including `langgraph==1.0.8`, which was **unsatisfiable as written**:
it needs `langchain-core>=1.0` while the same file pinned `langchain-core==0.3.74`.

> **The lesson:** uv didn't create these conflicts, it *surfaced* them. pip would have
> installed something and let you discover the breakage at runtime, in week six.

Finally:

```powershell
Get-Content .python-version           # 3.11
Get-Content uv.lock -TotalCount 4     # requires-python = "==3.11.*"
```

---

## Part 4 — The VS Code mechanics (15 min)

The part that makes this "practical in VS Code" rather than a terminal recording.

### 4.1 — Make the filesystem visible (the core trick)

Already used throughout, but name it explicitly now. Reset and do it once more,
deliberately, with the Explorer expanded:

```powershell
cd "C:\Users\Lucifer\python_workspace\coding_ninja\uv-lesson\demo"
uv init watchme --app --vcs none --python 3.12
cd watchme
uv add httpx
```

`.venv/` and `uv.lock` appear **while they watch**. Nothing explains "uv owns these
files" faster than seeing them born.

### 4.2 — Diff-driven teaching

1. Open `pyproject.toml` in the editor, keep it visible.
2. Run `uv add rich` in the terminal → **the open file changes under them.**
3. Right-click the tab → **Open Timeline**, and diff against the previous state.

They see *exactly* what each command mutates. Do the same with `uv remove rich`.

### 4.3 — The interpreter-picker gotcha (demonstrate the failure)

This is the one that actually bites your students, so let it fail on purpose first.

1. `Ctrl+Shift+P` → **Python: Select Interpreter**.
2. With `coding_ninja` open as the workspace root, the `demo/watchme/.venv` you just
   made is **not** offered. Neither is `Module 2 - RAG/.venv`.
3. Explain: **VS Code auto-discovers a `.venv` only at the workspace root.** These live
   in subfolders, so they're invisible to the picker.
4. Show the two fixes:
   - *Enter interpreter path…* and point at `.venv\Scripts\python.exe` manually, or
   - open the module folder directly as the workspace.

### 4.4 — Notebook kernels (the fix your course actually uses)

1. Open [`session2.ipynb`](../Module%202%20-%20RAG/Session%202%20-%20Building%20Blocks%20of%20RAG/session2.ipynb).
2. Kernel picker, top right → the entry reads **`module2-rag`**.
3. Explain why it's there — it was registered once, from inside the uv env:

```powershell
uv run python -m ipykernel install --user --name module2-rag --display-name "Module 2 - RAG (uv 3.11)"
```

`uv run` guarantees the *uv* environment is what gets registered. Show the roster:

```powershell
uv run python -m jupyter kernelspec list
```

Tie it back to the kernel table in [`README-uv.md`](../README-uv.md). This closes the
loop: the kernel they select every single week is a uv environment.

> If the picker looks stale: `Ctrl+Shift+P` → **Developer: Reload Window**.

### 4.5 — Housekeeping to mention

- `uv run jupyter lab` — notebooks without ever activating anything.
- Add `.venv/` to `.gitignore`; **commit `uv.lock`**.
- A `.venv` at the workspace root is the frictionless case — subfolder projects need
  either a registered kernel or a manual interpreter path.

---

## Closing (2 min)

Put the five commands that cover 95% of their work on screen and stop there:

```powershell
uv init      # start
uv add       # need a package
uv sync      # match the lock exactly
uv run       # run anything, never activate
uv lock      # re-resolve deliberately
```

Then the one-sentence version: **"`pyproject.toml` is what you want, `uv.lock` is what
you got, `.venv` is disposable, and you never activate anything."**

Hand out [uv-cheatsheet.md](uv-cheatsheet.md).

---

## Teardown

```powershell
cd "C:\Users\Lucifer\python_workspace\coding_ninja\uv-lesson"
.\reset-demo.ps1 -RemoveTools
```

This empties `demo/`, uninstalls any tools from Act 3, **and** sweeps stray demo projects
out of `uv-lesson/` itself — because running `uv init demo-app` one directory too high is
easy to do, and a project left there is neither gitignored nor caught by the wipe.

Only positively identified artifacts are removed: directories containing a
`pyproject.toml`, plus the known stray files (`analyze.py`, `requirements.txt`). The
lesson's own files are on an explicit keep-list, and anything else you leave in the folder
survives. Each removal is printed.

---

## If something goes wrong on stage

| Symptom | Cause | Fix |
|---|---|---|
| `uv init` yields `requires-python = ">=3.7"` | Anaconda 3.7.7 found first | You forgot `--python 3.12`. Delete the folder, redo. |
| `uvx` fails, `SyntaxError: Non-UTF-8 code … cowsay.exe` | **A conda env is active** (prompt shows `(base)`). Conda's Python hijacks uv's console-script launcher. | `conda deactivate`, then retry. Clearing `PYTHONPATH` does not help. |
| `uv pip install` reports a path in a *different* module | **A virtualenv is active** — `uv pip` follows `$VIRTUAL_ENV` | `deactivate`, or pass `--python <path-to>\.venv` explicitly. |
| A long Python download stalls Act 2 | Cache not warmed | `uv python install 3.12 3.13` and carry on talking. |
| Kernel picker missing `module2-rag` | Stale VS Code cache | *Developer: Reload Window*. |
| `uv add` is slow | Cold cache / network | Say so — it's honest, and the *second* run makes the point better anyway. |
| `uv build` → *"Multiple top-level modules discovered in a flat-layout"* | A stray `.py` (usually `analyze.py` from Act 4) is sitting in an `--app` project, which has no `[build-system]` and falls back to setuptools autodiscovery | Move the stray file out, or build a `uv init --package` project instead. |
| Demo folder is a mess | Previous run | `.\reset-demo.ps1` — 2 seconds, always safe. |
