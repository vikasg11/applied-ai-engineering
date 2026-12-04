# Engineering Standards

## Python

- Use Python 3.12 or later.
- Use only Python standard library dependencies.
- Provide type annotations for all functions.
- Separate business logic from command-line handling.
- Use argparse for command-line arguments.

## Error handling

- Handle missing files and malformed JSON gracefully.
- Validate required input fields and their types.
- Reject negative latency values.
- Return a non-zero exit code for invalid input.
- Do not expose unnecessary stack traces to end users.

## Testing

- Use unittest from the Python standard library.
- Include tests for normal input, empty input, malformed input and invalid records.
- Execute the tests before reporting completion.

## Documentation

- Provide a concise README with execution and testing instructions.
- Document assumptions and known limitations.

## Security and maintainability

- Avoid unnecessary dependencies and abstractions.
- Do not modify files outside the current repository.
- Do not commit or push changes.
- Report validation results and outstanding issues.
