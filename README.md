# taskrunner

A Python-based task runner with YAML configuration support for flexible command execution.

## Features

- **YAML Configuration**: Define tasks in a simple YAML file with common arguments inheritance
- **Flexible Task Definition**: Tasks can be defined as simple strings or objects with descriptions  
- **Argument Merging**: Smart merging order: common → task-specific → user arguments
- **Multiple Output Formats**: Basic text output and Rich formatted tables with colors
- **CLI Interface**: Full-featured command line with help, diagnostics, and dry-run modes
- **TaskWarrior Integration**: Designed to work seamlessly with TaskWarrior commands

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd taskrunner

# Install dependencies
uv sync

# Install in development mode
uv pip install -e .
```

## Configuration

### Basic Configuration

Create a YAML configuration file (default locations checked in order):
1. `-c/--config` explicit path
2. `TASKRUNNERRC` environment variable  
3. `$HOME/.taskrunnerrc`

Example `~/.taskrunnerrc`:

```yaml
# Simple task definition
catfood: +catfood Fed cat

# Task with description
litter:
  arguments: +litter Clean litterboxes
  description: "Clean litterboxes once a day"

# Common arguments inherited by all tasks
common: task rc.verbose=blank,header,label,new-uuid rc.context=none
```

## Usage

### Command Line Options

```bash
taskrunner [OPTIONS] [TASK_NAME] [USER_ARGS...]

Options:
  -h, --help          Show help message
  -c, --config FILE   Specify config file location
  -n, --dry-run       Don't execute any commands
  -v, --verbose       Print commands before running them
  -V, --version       Print version
  --color             Use colored output
```

### Special Functions

When used as the **only argument**:
- `help`: Show help (same as `--help`)
- `diag`: Display version and config file location
- `list`: List all available tasks

### Examples

```bash
# List available tasks
taskrunner list

# List tasks with colored output
taskrunner list --color

# Dry run to see what would execute
taskrunner --dry-run catfood 53g dry food

# Execute task with verbose output
taskrunner --verbose catfood 53g dry food

# Using specific config file
taskrunner -c /path/to/config.yaml litter
```

### Execution Flow

Tasks are executed by merging arguments in this order:
1. **Common arguments** (from `common` key)
2. **Task-specific arguments** (from task definition)  
3. **User arguments** (provided on command line)

Resulting command:
```bash
task rc.verbose=blank,header,label,new-uuid rc.context=none +catfood Fed cat 53g dry food
```

## Development

### Project Structure

```
src/taskrunner/
├── __init__.py      # Package initialization and exports
├── cli.py           # Main CLI entry point  
├── config.py        # YAML configuration loading and merging
├── presenter.py     # Output formatting (Basic/Rich presenters)
└── taskrunner.py    # Core TaskRunner class and argument parsing
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src/taskrunner --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_config.py
```

### Code Quality

```bash
# Run linting and auto-fix
uv run lint

# Check formatting  
uv run format
```

## Architecture

### Component Design

- **Config**: Handles YAML loading, validation, and argument merging
- **TaskRunner**: Core orchestration, argument parsing, and execution flow
- **Presenter**: Strategy pattern for output formatting (text vs Rich)
- **CLI**: Thin entry point that wires components and handles presenter selection

### Error Handling

- Graceful fallback when Rich is not available
- Comprehensive error messages for missing tasks/configs
- Clear separation between user errors and system failures

## Testing

The project includes comprehensive test coverage:

- **45 tests** covering all components
- **91% code coverage** with edge case testing  
- **Integration tests** for full CLI workflows
- **Mocking strategy** for isolated component testing

Test files:
- `test_config.py`: Configuration loading and merging logic
- `test_presenter.py`: Output formatting for both presenters
- `test_taskrunner.py`: Core task execution and argument parsing
- `test_cli.py`: CLI entry point and presenter selection

## License

[Add your license here]