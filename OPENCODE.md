# Code style
- Avoid manual string formatting with % or .format(); use f-strings
- Use 4-space indentation, 120-128 character line length
- Prefer short, concise one-liners like "if condition: my_function()" when readable
- Prefer OO/classes when it makes sense

# Workflow
- Be sure to typecheck when you're done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance
- Never modify code unrelated to the issue simply to reformat.

# Error handling
- Always fail fast when something unexpected happens — raise immediately rather than returning None, empty containers, sentinel values, or logging-and-continuing
- Prefer standard exception classes over custom exceptions unless the application has a clear, specific need to catch that exact error type downstream
- Do not swallow exceptions with bare except: or overly broad except Exception:
- Avoid returning error codes / status tuples (return None, "error msg") instead of raising
- Do not catch-and-re-raise with no added context unless you are adding meaningful information
- Avoid try/except/else/finally blocks that are unnecessarily large (wrap only the minimal risky statement — large blocks hide the true source of exceptions)

# Testing
- Place temporary files in ./tmp
- When manually testing config files, prefer short durations when reasonable (e.g., 2 seconds, not 30 seconds)
- lint, typecheck and tests must pass
