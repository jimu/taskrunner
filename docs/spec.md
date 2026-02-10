# Stretch - Guided Stretch Timer TUI
## 1. Overview / Purpose
This is a Python app for guided stretch sessions

## 2. Features / Functional Requirements
- Starts paused on first exercise
- Per-exercise countdown timer with dynamic progress bar
- User can pause/resume, skip current exercise, quit
- Beeps & pauses when each exercise time expires
- Session summary (active stretch time vs wall-clock time)
- Optional Taskwarrior integration via lifecycle hooks
- Command-line flags: --help, --version, --dry-run, --diag

## 3. User Interface & Interaction
### 3.1 Layout & Rendering Rules

- Single-line per exercise
- Format: `Exercise Name | Xs | [progress bar] | [remaining] [status]`
- Bar is elastic: fills remaining horizontal space after other fixed-width parts
- Status indicators: (empty) = running, PAUSED, SKIPPED
- No screen clear / preserve scrollback

### 3.2 Example Screens

Before any action:

```
Right Leg Raise     | 60s | ████████████████████████████████████████ 60   PAUSED
```

After pause → resume → some time passed:

```
Right Leg Raise     | 60s | ████████████████████████░░░░░░░░░░░░░░░░ 45
```

After finish → next exercise:

```
Right Leg Raise     | 60s | ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  0
Left Leg Raise      | 60s | ████████████████████████████████████████ 60   PAUSED
```

### 3.3 Keyboard Controls

- `Space` → toggle pause/resume
- `x` / `X` → skip current exercise
- `q` / `Q` → quit
- `Ctrl+C` → graceful quit

### 3.4 Audio / Feedback

- Terminal bell (`\a`) on exercise completion
- No other sounds

## 4. Command Line Interface

```text
usage: stretch [--help] [--version] [--dry-run] [--diag]

Options:
  -h, --help     Show this help message and exit
  -v, --version  Show version and exit
  -n, --dry-run  Do not execute any hooks
  --diag         Print TASKRC, STRETCH_CONFIG paths, version, etc.
  -c, --config   Alternate config file
```

## 5. Configuration

Default Location: `~/.config/stretch/config.yaml`

### 5.1 Schema / Structure

```yaml
exercises:
  - Leg Raise (R): 60
  - Leg Raise (L): 60
  - Chin to Chest: 20; Neck flexion

task:
  common_args: "rc.verbose=blank,header,label,new-uuid rc.context=none"

hooks:
  on_start:    "task start:now stretch +Q2"
  on_complete: "task {uuid} done {exercise_count} exercises {active_seconds}s +stretch"
  on_quit:     "task {uuid} done {exercise_count}/{total_exercises} exercises {active_seconds}s"
  on_abort:    "task {uuid} delete"
```

variable substitution:
  - `{uuid}` - is returned by the on_start hook
  - `{exercise_count}` - is the number of completed exercises in the session
  - `{total_exercises}` - is the total number of defined exercises
  - `{active_seconds}` - is total time spent actively exercises

When a hook is executed, the first word is the "command" (e.g., task). check the top level keys for this command name, and if present, add common_args to the command's arguments.

For example, when executing hook "on_start: mycommand alpha" and KV "mycommand: {common_args: beta}" exists, add "beta" to the args, i.e., "mycommand alpha beta"

## 6. Data & State

- What is tracked during runtime
  - Active stretch seconds (only when not paused)
  - Count of completed exercises

## 7. Hooks & Integrations

- on_start is triggered when the application starts
- Top level key <command>.common_args are added to the command's arguments whenever the command is executed.
- `--dry-run` behavior - when specified, no hooks are ever executed

## 8. Architecture / High-level Design

- Separation: business logic vs presentation
- Presenter interface / abstract base class
  - `draw_current_exercise()`
  - `update_timer(remaining, percent)`
  - `show_summary(stats)`
  - `beep()`
  - Planned simple implementation: pure ANSI
