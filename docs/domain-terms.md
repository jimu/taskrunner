# Glossary of Domain Terms for Stretch Timer

This document provides a concise glossary of core domain-specific terms used within the Stretch Timer codebase. Its purpose is to aid AI coding agents and developers in quickly understanding the exact meaning of central concepts.

## Core Concepts

- **Exercise**: A single unit of activity within a stretch session, defined by a name, a specific duration in seconds, and an optional descriptive text. Exercises are performed sequentially as part of a session.

- **Session**: A complete sequence of exercises, managed by the Stretch Timer. A session progresses through exercises, handles user interactions (like pause/skip/quit), and tracks overall statistics.

- **Workout**: A named collection of exercises defined under a top-level key in the configuration file. Users can specify a particular workout to run; "exercises" is the default workout name if none is explicitly provided.

- **Hook System**: A flexible mechanism allowing the Stretch Timer to integrate with external command-line tools or scripts. Hooks are triggered at specific lifecycle events of a session (e.g., `on_start`, `on_complete`, `on_quit`, `on_abort`) and can use session-specific variables for dynamic command construction.

- **Presenter**: An abstract interface responsible for rendering the Stretch Timer's current state and progress to the user. Different implementations of the Presenter (e.g., `ANSIPresenter`) can target various user interfaces while keeping the core logic separate.

- **TUI (Terminal User Interface)**: The text-based graphical interface through which users interact with the Stretch Timer. The `ANSIPresenter` is an example of a component that renders the TUI.

- **Dry-Run Mode**: An operational mode for the Stretch Timer where all configured external hooks are simulated but *not* actually executed. This is useful for testing configurations without side effects.

- **Taskwarrior Integration**: The specific capability to interact with the Taskwarrior task management command-line tool. This integration is facilitated through the Hook System, enabling actions like starting or completing tasks based on session events.

- **SessionConfig**: A data structure (dataclass) that consolidates all configuration parameters required for a Stretch Timer session. This includes the list of exercises, hook definitions, Taskwarrior settings, and display preferences.

- **InputEvent**: An enumerated type representing various user actions received by the Stretch Timer, such as pausing the current exercise, skipping to the next, or quitting the entire session.

- **Timer**: A fundamental utility class used to manage time-based operations for individual exercises. It tracks a predefined duration, monitors elapsed time, and maintains its state (e.g., running, paused, completed).

- **IntervalTimer**: A utility class designed to trigger actions at regular, predefined time intervals. It is often used for controlling the refresh rate of UI updates to ensure a smooth user experience.