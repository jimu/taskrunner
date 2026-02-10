# Requirements

1) Read the md files in the project root.
2) Requirements
  * Create a python script
  * -h/--help flags
  * the config file location is
    1. defined by -c/--config argument, when specified.
    2. defined by the TASKRUNNERRC environment variable
    3. $HOME/.taskrunnerrc
  * There are several special first positional argument that run a special function: help, diag, and list. If not in the first position, they are not special and should not be treated as such
  * when diag is the only argument, display the version and current config file location and exit
  * when help is the only argument, display help (same as --help) and exit
  * The config file is a yaml file, each of the top level keys is a "task type"
  * when any other argument is specified, understand the first argument as the "task name" and the remaining arguments as "user arguments"
  * expect the task_name to be a top level key in the config. Abort if it is not present
  * the value of the task_name will be either:
    * A string - Understand this to be a set of "task arguments" to be merged with the "user arguments"
    * A dict
      * use the "arguments" key as the set of "task arguments" and treat as above
      * use the "description" key (if present) to describe the task
 * the "-n/--dry-run" optional argument means to not execute any commands
 * the "-v/--verbose" optional argument means to print any commands before running them
 * the "-V/--version" optional argument means to print the version of the script
 * when the special function "list" is supplied, list all the top level keys followed by the description (if present)
 * when --color is specified, use the Rich python library to format list as a table and provide colored output.
 * Create two Presenter classes. The basic presenter should strip any color-markdown and just output text (uses this for most tests), while the RichPresenter uses color markdown and formats the list as a table using Rich tables.
 * There is a special key that may appear in the config file that should not be used as a "task name": "common"
   * the common value is a string of arguments (common task arguments0 that should be merged with the other arguments
 * merge arguments in this order:
   1. common arguments
   2. task specific arguments
   3. user arguments
 * use OO
 * run "just lint" after each task

# Sample Config

```yaml
# data/taskrunner.yaml
catfood: +catfood Fed cat
litter:
  arguments: +litter Clean litterboxes
  description: "Clean litterboxes once a day"
common: task rc.verbose=blank,header,label,new-uuid rc.context=none
```

# Example execution
```bash
$ taskrunner -v catfood 53g dry food
task rc.verbose=blank,header,label,new-uuid rc.context=none +catfood Fed cat 53g dry food
$ taskrunner list
Taskrunner v0.1.0
  - catfood
  - litter (Clean litterboxes once a day)
$ taskrunner list --color
Taskrunner v0.1.0

| Task      | Description                  |
+-----------+------------------------------+
| [bold]catfood[/bold]   |                              |
| [bold]litter[/bold]    | Clean litterboxes once a day |
```
IMPORTANt: the above sample Rich tabular output is not a requirement. Rely on the Rich library for exact formating.
