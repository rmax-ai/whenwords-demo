[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/) [![Status: Prototype](https://img.shields.io/badge/status-prototype-lightgrey.svg)](#) [![Tests: pytest](https://img.shields.io/badge/tests-pytest-brightgreen.svg)](#)

# whenwords

A focused, dependency-free Python library for human-friendly time and duration formatting and parsing.

```python
from whenwords import timeago

print(timeago(1704067170, reference=1704067200))  # => "just now"
```

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Testing](#testing)
- [Spec & test data](#spec--test-data)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

## Features

- **timeago** — human-readable relative times (e.g. `"3 hours ago"`, `"in 1 minute"`)
- **duration** — format a duration in seconds (e.g. `"1 hour, 1 minute"`) or compact (`"1h 1m"`)
- **parse_duration** — parse strings like `"2h30m"`, `"2:30"`, or `"2.5 hours"` into seconds
- **human_date** — contextual calendar dates (`Today`, `Yesterday`, `Last Saturday`)
- **date_range** — friendly date ranges (e.g. `"January 15–22, 2024"`)

## Quick Start

```python
from whenwords import timeago, duration, parse_duration, human_date, date_range

# Relative time
print(timeago(1704067170, reference=1704067200))  # -> "just now"

# Duration formatting
print(duration(3661))                             # -> "1 hour, 1 minute"
print(duration(3661, {"compact": True}))        # -> "1h 1m"

# Parsing durations
print(parse_duration("2h30m"))                  # -> 9000

# Contextual dates
print(human_date(1705276800, reference=1705276800))  # -> "Today"

# Date ranges
print(date_range(1705276800, 1705881600))         # -> "January 15–22, 2024"
```

## Installation

Copy `whenwords.py` into your project. The library itself has no runtime dependencies. (PyYAML is useful for running the test harness.)

## Testing

Run the included tests with:

```bash
python3 test_whenwords.py
```

You can also run the test file with pytest:

```bash
python3 -m pytest
```

## Spec & test data

This implementation follows the spec in [`.self/SPEC.md`](.self/SPEC.md) and the canonical test data in [`.system/tests.yaml`](.system/tests.yaml).

## Contributing

Contributions are welcome. Please follow these guidelines:

- Keep changes small, focused, and deterministic.
- Add tests for new behavior and ensure the whole suite passes.
- Open an issue to discuss larger changes before implementing them.

## License

This project is available under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements

Inspired by [dbreunig/whenwords](https://github.com/dbreunig/whenwords).
