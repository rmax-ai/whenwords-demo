# whenwords Python Usage

`whenwords` is a relative time formatting library.

## Installation

Copy `whenwords.py` into your project. Requires `PyYAML` for running tests, but the library itself has no dependencies.

## Examples

```python
from whenwords import timeago, duration, parse_duration, human_date, date_range
import datetime

# Relative time
timeago(1704067170, reference=1704067200) 
# => "just now"

# Duration formatting
duration(3661)
# => "1 hour, 1 minute"

duration(3661, {"compact": True})
# => "1h 1m"

# Parsing durations
parse_duration("2h 30m")
# => 9000.0

# Contextual dates
human_date(1705276800, reference=1705276800)
# => "Today"

# Date ranges
date_range(1705276800, 1705881600)
# => "January 15–22, 2024"
```

## Running Tests

```bash
python3 test_whenwords.py
```
