# n8n AI Workflows

An n8n-style workflow checker. A run goes trigger, then summarize, then a destination.

People look this up as `n8n ai agent github` when they want source code they can run, read, and change.

## Features

- The three node types are required.
- Connections must follow that order.
- A missing node fails the check.
- A valid flow returns the node names.

## Quick start

```bash
python n8n_ai_workflows.py
python test_n8n_ai_workflows.py
```

## Example

```python
from n8n_ai_workflows import check
print(check(["webhook", "summarize", "sheet"]))
```

## How it fits together

check() validates the workflow before you import it into n8n.

## Limits

This is the workflow contract, not a hosted n8n instance.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
