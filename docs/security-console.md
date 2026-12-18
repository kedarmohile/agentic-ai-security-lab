# AASL Platform Architecture

AASL v0.9 is an open-source agentic AI security platform with three distinct product experiences that share one evidence engine.

## Product surfaces

### Academy

Gamified, evidence-gated learning:

- learning paths and missions;
- secure + vulnerable scenario completion;
- XP and operator ranks;
- guided hunts;
- all 16 MITRE ATLAS tactics visible as either mission-linked or roadmap;
- commercial product-pattern references shown as unaffiliated examples.

### Career Lab

Role-based interview preparation:

- 26 practical cybersecurity role tracks;
- entry, mid, senior, principal, manager, and executive levels;
- technical depth, architecture, proactive security, adversarial scenarios, metrics, hands-on execution, tradeoffs, behavioral influence, scale, and leadership;
- NIST NICE concepts used for breadth and structure without claiming one-to-one job-title equivalence.

### Target Lab

Assessment of user-owned or authorized repositories:

- local path registration;
- GitHub URL registration and explicit shallow clone;
- heuristic capability discovery;
- mapping to compatible Labs 01-05;
- explicit adapter scaffolding;
- trusted `.aasl/target.json` execution manifest;
- persisted target-run history.

Target Lab does not silently execute arbitrary repository code.

## Shared security engine

The five current labs remain the core security invariants:

1. cross-actor persistent memory isolation;
2. privileged tool authorization;
3. delayed retrieval / memory poisoning;
4. confused-deputy delegation;
5. agent credential scope leakage.

Built-in lab runs are deterministic and side-effect-free.

## Runtime

```text
Browser
  |
  | HTTP / JSON
  v
console_server.py
  |
  +-- orchestration.py
  |     +-- Labs 01-05
  |     +-- hunts
  |     +-- scores / findings / timelines
  |
  +-- product_experiences.py
  |     +-- Academy paths / missions / ATLAS map
  |     +-- Career role catalog / interview sessions
  |     +-- Target registry / analysis / adapters
  |
  +-- career_simulations.py
  |     +-- interview evaluation
  |     +-- role-specific simulation range
  |     +-- hints / scoring / exemplar feedback
  |
  +-- model_evaluator.py
  |     +-- deterministic offline fallback
  |     +-- optional OpenAI Responses API evaluation
  |     +-- weighted rubrics / mastery threshold
  |
  +-- security_frameworks.py
  |     +-- OWASP Web 2025
  |     +-- OWASP LLM 2026
  |     +-- OWASP Agentic 2026
  |     +-- MITRE ATLAS focus techniques
  |
  +-- vm_runtime.py
  |     +-- Multipass lifecycle
  |     +-- Git-stored guest blueprints
  |
  +-- local state
        +-- runs.jsonl
        +-- cases.jsonl
        +-- targets.json
        +-- target_runs.jsonl
        +-- target_repos/
        +-- career_attempts.jsonl
```

### Local state directory

The console uses `--state-dir` when supplied, otherwise `AASL_STATE_DIR`, otherwise `.agentic-ai-security-lab/`. Relative paths are resolved from the directory where you launch the console.

The repository ignores the default directory, but a custom path such as `local-data/console/` is not ignored by default. Local state can contain run evidence, case notes, target metadata, and evaluation history. Prefer a private directory outside the checkout:

```bash
agentic-ai-console --state-dir "$HOME/.local/state/aasl"
```

If you keep `local-data/console/` inside the checkout, add `/local-data/console/` to `.git/info/exclude` before running the console. An ignore rule does not protect files already tracked by Git.

If history looks empty after starting the console from another directory, check the state path before rerunning anything. Restart with `--state-dir` pointing to the original directory to see its saved runs, cases and Career Lab attempts. For a backup, stop the console before copying the directory and keep the copy private. Target registrations can refer to paths on the original machine, so copying state alone is not a portable transfer of those targets.

## HTTP API

### Core lab / operations APIs

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/catalog` | GET | Lab and hunt metadata |
| `/api/status` | GET | Current lab posture summary |
| `/api/runs` | GET | Built-in run history |
| `/api/run` | POST | Execute one built-in lab scenario |
| `/api/findings` | GET | Evidence-supported findings |
| `/api/cases` | GET/POST | Local investigation cases |

### Academy APIs

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/academy` | GET | Learning paths, missions, ATLAS tactics, reference patterns |
| `/api/academy/progress` | GET | XP, rank, and mission completion from actual lab runs |

### Career Lab APIs

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/career` | GET | Role catalog, levels, NICE and framework context |
| `/api/interview` | POST | Generate a multi-angle interview session |
| `/api/career/simulations` | POST | Get role-specific hands-on simulations |
| `/api/career/evaluate-interview` | POST | Evaluate one interview answer |
| `/api/career/evaluate-simulation` | POST | Evaluate one simulation task |
| `/api/career/attempts` | GET | Local interview/simulation attempt history |
| `/api/career/evaluator` | GET | Evaluator provider/model/mastery status |

### Target Lab APIs

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/targets` | GET/POST | List or register targets |
| `/api/targets/analyze` | POST | Analyze a local target |
| `/api/targets/clone` | POST | Shallow-clone and analyze a GitHub target |
| `/api/targets/scaffold` | POST | Create adapter scaffold and empty manifest |
| `/api/targets/run` | POST | Run an explicitly configured trusted adapter |

## Website navigation

The three top-level product tabs are:

1. **Academy**
2. **Career Lab**
3. **Target Lab**

The security-operations views remain available underneath the platform:

- Command Center;
- Hunts;
- Findings;
- Runs;
- Cases;
- Labs;
- Attack Graph;
- Evidence.

## Security boundary

The local console binds to `127.0.0.1:8877` by default.

It is intended for local research and development. Authentication, TLS termination, multi-user isolation, and remote-execution controls are not implemented. Do not expose the server directly to the internet.

Target Lab execution has an additional trust boundary:

- analysis does not execute repository code;
- active target execution requires `.aasl/target.json`;
- commands run without a shell;
- commands run from the target repository root;
- the execution environment is intentionally minimal;
- execution has a 120-second timeout.

See [Target Adapter Manifest](target-manifest.md) for the target execution contract.


## Portable VM APIs

VM-backed Career Lab exercises use text-based Git blueprints and Multipass.

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/vm/catalog` | GET | Provider status and packaged VM blueprints |
| `/api/vm/status` | POST | Inspect one AASL VM instance |
| `/api/vm/start` | POST | Materialize/start a guest from its Git blueprint |
| `/api/vm/reset` | POST | Destroy and recreate the selected guest |
| `/api/vm/stop` | POST | Stop the selected guest |
| `/api/vm/destroy` | POST | Delete and purge only the selected AASL guest |

VM disks are never committed to the repository. See [Portable VM Labs](vm-labs.md).


## Career Lab voice

Interview Studio can use browser-native Web Speech capabilities:

- speech synthesis for interviewer questions;
- speech recognition for learner answers when supported.

Voice is progressive enhancement; typed answers remain the fallback.
