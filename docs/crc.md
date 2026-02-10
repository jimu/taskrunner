# Component-Responsibility-Collaborator (CRC) Documentation

## Core Components

### Timer (src/stretch/timer.py:14)
**Responsibilities:**
- Manage countdown timing with precise state tracking
- Handle timer states (running, paused, completed)
- Calculate elapsed, remaining, and progress metrics

**Collaborators:**
- Used by `Exercise` for individual exercise timing
- No external dependencies

### Exercise (src/stretch/core.py:22)
**Responsibilities:**
- Represent individual stretch exercises with name, duration, description
- Track exercise completion status (pending, running, completed, skipped)
- Manage exercise-specific timer lifecycle

**Collaborators:**
- Uses `Timer` for time tracking
- Managed by `Session` 
- Consumes configuration from `config.py`

### Session (src/stretch/core.py:52)
**Responsibilities:**
- Coordinate sequence of exercises through a stretch session
- Handle user actions (pause/resume, skip, navigate)
- Track session statistics and timing
- Manage exercise progression logic

**Collaborators:**
- Manages multiple `Exercise` instances
- Consumed by `cli.py` for execution
- Provides data to `ANSIPresenter` for display
- Triggers `HookExecutor` events

## Configuration Components

### Config (src/stretch/config.py)
**Responsibilities:**
- Load and validate YAML configuration files
- Parse exercise configurations (dict or string format)
- Provide default values for optional settings
- Handle configuration merging and validation

**Collaborators:**
- Used by `cli.py` to initialize session
- Provides data to `Session` and `HookExecutor`
- No external dependencies beyond PyYAML

## Presentation Components

### Presenter (src/stretch/presenters/base.py:8)
**Responsibilities:**
- Define abstract interface for UI rendering
- Establish contract for exercise display, progress updates, summaries

**Collaborators:**
- Base class for `ANSIPresenter`
- Used by `cli.py` for polymorphic display

### ANSIPresenter (src/stretch/presenters/ansi.py:9)
**Responsibilities:**
- Render terminal-based user interface with ANSI codes
- Display exercise progress bars and timing information
- Handle session summaries and notifications
- Manage terminal state (line clearing, cursor positioning)

**Collaborators:**
- Implements `Presenter` interface
- Consumed by `cli.py` for display
- Uses `Exercise` and `SessionStats` data

## Hook System

### HookExecutor (src/stretch/hooks.py:13)
**Responsibilities:**
- Execute external commands at session lifecycle points
- Perform variable substitution in hook commands
- Handle task management integration
- Manage dry-run and verbose execution modes

**Collaborators:**
- Consumes `Config` for hook definitions
- Triggered by `cli.py` at session events
- Interfaces with external `task` command

## CLI Interface

### CLI (src/stretch/cli.py)
**Responsibilities:**
- Parse command-line arguments and options
- Orchestrate application startup and session execution
- Handle terminal I/O and user input
- Coordinate all components during session runtime

**Collaborators:**
- Creates and manages `Session`, `ANSIPresenter`, `HookExecutor`
- Uses `config.py` for configuration loading
- Handles timing with `IntervalTimer`

## Utility Components

### IntervalTimer (src/stretch/utils/timing.py:28)
**Responsibilities:**
- Provide periodic timing triggers for display updates
- Manage interval-based event scheduling
- Handle timer resets and state

**Collaborators:**
- Used by `cli.py` for display refresh timing
- No external dependencies



## Architecture Flow

1. **Initialization**: `CLI` loads `Config` → creates `Session`, `ANSIPresenter`, `HookExecutor`
2. **Session Execution**: `Session` manages `Exercise` sequence → each `Exercise` uses `Timer`
3. **Display**: `CLI` updates `ANSIPresenter` with session data → renders to terminal
4. **User Interaction**: `CLI` captures input → updates `Session` state
5. **External Integration**: `Session` events trigger `HookExecutor` → executes external commands
6. **Timing**: `IntervalTimer` controls display refresh → individual `Timer` handles exercise countdown