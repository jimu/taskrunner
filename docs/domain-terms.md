# Glossary of Domain Terms for TaskRunner

This document provides a concise glossary of core domain-specific terms used within the TaskRunner codebase. Its purpose is to aid AI coding agents and developers in quickly understanding the exact meaning of central concepts.

## Core Concepts

### Task
A named configuration entry that defines a command or set of arguments to be executed. Tasks are defined in the YAML configuration file and can be either:
- **String format**: Direct command arguments (e.g., `"+catfood Fed cat"`)
- **Object format**: Structured definition with `arguments` and optional `description` fields

### Common Arguments
Arguments inherited by all tasks, defined under the `common` key in the configuration. These are merged with task-specific arguments before user arguments are applied.

### User Arguments
Arguments provided by the user on the command line after the task name. These have highest priority in the argument merging process.

### Argument Merging
The process of combining arguments from three sources in a specific order:
1. Common arguments (from `common` key)
2. Task-specific arguments (from task definition)
3. User arguments (from CLI)

### Presenter
Output formatting strategy that abstracts how results are displayed to users:
- **BasicPresenter**: Plain text output without formatting
- **RichPresenter**: Colored, formatted output using Rich library

### Special Functions
Built-in commands that behave differently when used as the **sole argument**:
- `help`: Display help information
- `diag`: Show version and configuration diagnostics  
- `list`: Display all available tasks

### Config Resolution
The hierarchical process for finding the configuration file:
1. Explicit path via `-c/--config` argument
2. Environment variable `TASKRUNNERRC`
3. Default path `$HOME/.taskrunnerrc`

### Dry Run
Execution mode where commands are displayed but not actually executed. Controlled by `-n/--dry-run` flag.

### Verbose Mode
Execution mode where commands are printed before execution. Controlled by `-v/--verbose` flag.

## File Structure Terms

### Configuration File
YAML file containing task definitions and common arguments. Default locations follow Config Resolution hierarchy.

### TaskWarrior
External task management system that this tool is designed to wrap and enhance with configuration-based shortcuts.