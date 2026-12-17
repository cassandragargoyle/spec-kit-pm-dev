# Python Code Style Guide for spec-kit-pm-dev

## Overview

This document defines the Python coding standards for the spec-kit-pm-dev project.

## General Principles

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) as the base style guide
- Write Pythonic code - embrace Python idioms
- Prioritize readability and simplicity
- Use type hints for better code documentation

## Naming Conventions

### Modules and Packages

- Use lowercase with underscores: `user_service.py`, `data_processor.py`
- Keep names short and descriptive
- Avoid using names that conflict with built-in modules

### Classes

- Use PascalCase: `UserManager`, `DataProcessor`
- Exception classes should end with "Error": `ValidationError`

### Functions and Variables

- Use snake_case: `calculate_total()`, `user_name`
- Private functions/methods: prefix with underscore: `_internal_method()`
- "Really" private: double underscore: `__private_method()`

### Constants

- Use UPPER_SNAKE_CASE: `MAX_CONNECTIONS`, `DEFAULT_TIMEOUT`
- Define at module level

### Type Variables

```python
from typing import TypeVar

T = TypeVar('T')  # Generic type
UserT = TypeVar('UserT', bound='User')  # Bounded type
```

The naming conventions above are checked by rule [C0103](#c0103-invalid-name).

## Code Formatting

### Indentation

- Use 4 spaces (no tabs)
- Continuation lines should align with opening delimiter

```python
# Aligned with opening delimiter
def long_function_name(var_one, var_two,
                       var_three, var_four):
    print(var_one)

# Hanging indent
def long_function_name(
        var_one, var_two, var_three,
        var_four):
    print(var_one)
```

### Line Length

- Maximum 120 characters (relaxed from PEP 8's 79)
- Break lines at logical points
- Use parentheses for implicit line continuation

### Imports

```python
# Standard library imports
import os
import sys
from datetime import datetime
from typing import List, Optional, Dict

# Third-party imports
import numpy as np
import pandas as pd
from flask import Flask, request

# Local imports
from spec_kit_pm_dev.models import User
from spec_kit_pm_dev.services import UserService
from spec_kit_pm_dev.utils.helpers import validate_email
```

### Whitespace

```python
# Good
spam(ham[1], {eggs: 2})
if x == 4:
    print(x, y)
    x, y = y, x

# Bad
spam( ham[ 1 ], { eggs: 2 } )
if x == 4 :
    print(x , y)
    x , y = y , x
```

## Type Hints

### Basic Types

```python
from typing import List, Dict, Optional, Union, Any, Tuple

def process_user(
    name: str,
    age: int,
    emails: List[str],
    metadata: Optional[Dict[str, Any]] = None
) -> Tuple[bool, str]:
    """Process user data and return status."""
    return True, "Success"
```

### Complex Types

```python
from typing import TypedDict, Protocol, Callable

class UserDict(TypedDict):
    name: str
    age: int
    email: str

class Processor(Protocol):
    def process(self, data: str) -> str:
        ...

ProcessorFunc = Callable[[str], str]
```

## Documentation

### Module Docstrings

```python
"""
Module for handling user operations.

This module provides functionality for creating, updating,
and managing user accounts in the spec-kit-pm-dev system.

Examples:
    >>> from spec_kit_pm_dev.users import UserService
    >>> service = UserService()
    >>> user = service.create_user("John", "john@example.com")
"""
```

### Function/Method Docstrings

```python
def calculate_discount(
    price: float,
    discount_percent: float,
    max_discount: Optional[float] = None
) -> float:
    """
    Calculate the discounted price.
    
    Args:
        price: Original price of the item
        discount_percent: Discount percentage (0-100)
        max_discount: Maximum discount amount allowed
    
    Returns:
        The final price after applying discount
    
    Raises:
        ValueError: If discount_percent is not between 0 and 100
    
    Examples:
        >>> calculate_discount(100, 20)
        80.0
        >>> calculate_discount(100, 50, max_discount=30)
        70.0
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    
    discount = price * (discount_percent / 100)
    if max_discount:
        discount = min(discount, max_discount)
    
    return price - discount
```

### Class Docstrings

```python
class UserService:
    """
    Service for managing user operations.
    
    This class provides methods for creating, updating, and
    deleting users in the system.
    
    Attributes:
        repository: The user repository instance
        cache: Optional cache for user data
    
    Examples:
        >>> service = UserService(repository)
        >>> user = service.get_user("123")
    """
    
    def __init__(self, repository: UserRepository, cache: Optional[Cache] = None):
        """
        Initialize the UserService.
        
        Args:
            repository: Repository for user data persistence
            cache: Optional cache instance for performance
        """
        self.repository = repository
        self.cache = cache
```

## Project Structure

```text
spec-kit-pm-dev/
├── src/
│   └── spec-kit-pm-dev/
│       ├── __init__.py
│       ├── __main__.py
│       ├── api/
│       │   ├── __init__.py
│       │   └── routes.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── user.py
│       ├── services/
│       │   ├── __init__.py
│       │   └── user_service.py
│       ├── utils/
│       │   ├── __init__.py
│       │   └── helpers.py
│       └── config.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   └── integration/
├── docs/
├── requirements.txt
├── requirements-dev.txt
├── setup.py
├── pyproject.toml
└── README.md
```

## Best Practices

### Error Handling

```python
# Be specific with exceptions
try:
    process_data(data)
except FileNotFoundError as e:
    logger.error(f"File not found: {e.filename}")
    raise
except json.JSONDecodeError as e:
    logger.error(f"Invalid JSON at line {e.lineno}: {e.msg}")
    raise ValueError(f"Invalid JSON format") from e
except Exception as e:
    logger.exception("Unexpected error during processing")
    raise

# Custom exceptions
class UserNotFoundError(Exception):
    """Raised when a user cannot be found."""
    
    def __init__(self, user_id: str):
        self.user_id = user_id
        super().__init__(f"User not found: {user_id}")
```

### Context Managers

```python
from contextlib import contextmanager
from typing import Generator

@contextmanager
def database_connection() -> Generator[Connection, None, None]:
    """Context manager for database connections."""
    conn = create_connection()
    try:
        yield conn
    finally:
        conn.close()

# Usage
with database_connection() as conn:
    conn.execute("SELECT * FROM users")
```

### Decorators

```python
from functools import wraps
from typing import Callable, Any
import time

def retry(max_attempts: int = 3, delay: float = 1.0) -> Callable:
    """Retry decorator with exponential backoff."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay * (2 ** attempt))
            return None
        return wrapper
    return decorator

@retry(max_attempts=3, delay=1.0)
def fetch_data(url: str) -> Dict[str, Any]:
    """Fetch data from URL with retry logic."""
    return requests.get(url).json()
```

### List Comprehensions and Generators

```python
# Good - list comprehension for simple transformations
squares = [x**2 for x in range(10) if x % 2 == 0]

# Good - generator for memory efficiency
def process_large_file(filename: str) -> Generator[str, None, None]:
    with open(filename) as f:
        for line in f:
            if line.strip():
                yield line.strip().upper()

# Avoid complex comprehensions
# Bad
result = [process(x) for x in items if validate(x) and x.attr > 10 and x.status == 'active']

# Good
result = []
for item in items:
    if validate(item) and item.attr > 10 and item.status == 'active':
        result.append(process(item))
```

## Testing

### Test Structure

```python
import pytest
from unittest.mock import Mock, patch
from spec_kit_pm_dev.services import UserService

class TestUserService:
    """Test cases for UserService."""
    
    @pytest.fixture
    def service(self):
        """Create UserService instance for testing."""
        repository = Mock()
        return UserService(repository)
    
    def test_create_user_success(self, service):
        """Test successful user creation."""
        # Arrange
        user_data = {"name": "John", "email": "john@example.com"}
        expected_user = User(**user_data)
        service.repository.save.return_value = expected_user
        
        # Act
        result = service.create_user(**user_data)
        
        # Assert
        assert result == expected_user
        service.repository.save.assert_called_once()
    
    def test_create_user_invalid_email(self, service):
        """Test user creation with invalid email."""
        # Arrange
        user_data = {"name": "John", "email": "invalid"}
        
        # Act & Assert
        with pytest.raises(ValueError, match="Invalid email"):
            service.create_user(**user_data)
    
    @pytest.mark.parametrize("name,email,expected", [
        ("John", "john@example.com", True),
        ("", "john@example.com", False),
        ("John", "", False),
    ])
    def test_validate_user_data(self, service, name, email, expected):
        """Test user data validation with various inputs."""
        result = service.validate_user_data(name, email)
        assert result == expected
```

## Modern Python Features

### Dataclasses

```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class User:
    """User data model."""
    id: str
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    tags: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate data after initialization."""
        if not self.email or '@' not in self.email:
            raise ValueError("Invalid email address")
```

### Async/Await

```python
import asyncio
from typing import List

async def fetch_user(user_id: str) -> User:
    """Asynchronously fetch user data."""
    async with aiohttp.ClientSession() as session:
        async with session.get(f"/api/users/{user_id}") as response:
            data = await response.json()
            return User(**data)

async def fetch_multiple_users(user_ids: List[str]) -> List[User]:
    """Fetch multiple users concurrently."""
    tasks = [fetch_user(uid) for uid in user_ids]
    return await asyncio.gather(*tasks)
```

### Pattern Matching (Python 3.10+)

```python
def process_command(command: dict) -> str:
    """Process command using pattern matching."""
    match command:
        case {"action": "create", "type": "user", "data": data}:
            return create_user(data)
        case {"action": "delete", "type": "user", "id": user_id}:
            return delete_user(user_id)
        case {"action": "update", "type": type_, **kwargs}:
            return update_entity(type_, kwargs)
        case _:
            return "Unknown command"
```

## Code Example

```python
"""
User service module for spec-kit-pm-dev.

This module provides user management functionality including
creation, retrieval, update, and deletion of users.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
import logging
from dataclasses import dataclass, field

from spec_kit_pm_dev.models import User
from spec_kit_pm_dev.repositories import UserRepository
from spec_kit_pm_dev.exceptions import UserNotFoundError, ValidationError
from spec_kit_pm_dev.utils.validators import validate_email

logger = logging.getLogger(__name__)


@dataclass
class UserCreateRequest:
    """Request model for user creation."""
    name: str
    email: str
    password: str
    metadata: Dict[str, Any] = field(default_factory=dict)


class UserService:
    """
    Service for managing users in spec-kit-pm-dev.
    
    This service provides high-level operations for user management,
    including validation, business logic, and data persistence.
    """
    
    def __init__(self, repository: UserRepository) -> None:
        """
        Initialize the UserService.
        
        Args:
            repository: Repository for user data persistence
        """
        self.repository = repository
        logger.info("UserService initialized")
    
    def create_user(self, request: UserCreateRequest) -> User:
        """
        Create a new user.
        
        Args:
            request: User creation request data
        
        Returns:
            The created user instance
        
        Raises:
            ValidationError: If user data is invalid
        """
        logger.debug(f"Creating user: {request.email}")
        
        # Validate input
        if not validate_email(request.email):
            raise ValidationError(f"Invalid email: {request.email}")
        
        # Check for existing user
        if self.repository.find_by_email(request.email):
            raise ValidationError(f"User already exists: {request.email}")
        
        # Create user
        user = User(
            name=request.name,
            email=request.email,
            password_hash=self._hash_password(request.password),
            metadata=request.metadata,
            created_at=datetime.now()
        )
        
        saved_user = self.repository.save(user)
        logger.info(f"User created successfully: {saved_user.id}")
        
        return saved_user
    
    def get_user(self, user_id: str) -> User:
        """
        Retrieve a user by ID.
        
        Args:
            user_id: The user's unique identifier
        
        Returns:
            The user instance
        
        Raises:
            UserNotFoundError: If user doesn't exist
        """
        user = self.repository.find_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        return user
    
    def list_users(
        self,
        limit: int = 100,
        offset: int = 0,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[User]:
        """
        List users with pagination and filtering.
        
        Args:
            limit: Maximum number of users to return
            offset: Number of users to skip
            filters: Optional filters to apply
        
        Returns:
            List of users matching the criteria
        """
        return self.repository.find_all(
            limit=limit,
            offset=offset,
            filters=filters or {}
        )
    
    def _hash_password(self, password: str) -> str:
        """Hash a password for secure storage."""
        # Implementation would use bcrypt or similar
        return f"hashed_{password}"
```

## Tools and Automation

The tools below are dev dependencies of the project. `uv sync --inexact` installs them into `.venv`. Run them
with `uv run`, so that they use the project environment.

### Formatting

```bash
# Format with black
uv run black src/ tests/

# Sort imports with isort
uv run isort src/ tests/
```

### Pre-commit Configuration

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black
  - repo: https://github.com/PyCQA/isort
    rev: 5.12.0
    hooks:
      - id: isort
  - repo: https://github.com/PyCQA/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.0.0
    hooks:
      - id: mypy
  - repo: local
    hooks:
      - id: pylint
        name: pylint
        entry: uv run pylint
        language: system
        types: [python]
```

```bash
# Run all hooks on all files
uv run pre-commit run --all-files
```

### Testing Commands

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=spec-kit-pm-dev --cov-report=html

# Run specific test file
uv run pytest tests/test_user_service.py

# Run with verbose output
uv run pytest -v

# Run only marked tests
uv run pytest -m "unit"
```

## Linting

The standard linters of all CassandraGargoyle Python projects are `flake8`, `mypy` (strict) and `pylint`. Do not
use `ruff`: the team decided to use the same three linters in every project.

- `pylint` checks only the TIOBE rules adopted in [TIOBE Coding Standard Rules](#tiobe-coding-standard-rules)
- Run the linters before every commit and before you hand a branch to the tester
- `flake8` and `pylint`: run them on the changed files and compare the findings with the same files from `main`
  (`git show main:<file>`). Report and fix only the new findings
- `mypy` runs in strict mode. When `src/`, `tests/` and `scripts/` have no `mypy` findings, every finding is new:
  fix it before the commit and do not compare with `main`. While old findings still exist, compare with `main`
  as for `flake8`
- Run `mypy` over all three directories, not only over the changed files: a changed type in `src/` can break a
  test that was not changed
- Use `# type: ignore` only as a last resort, and always with the error code and a short reason:
  `# type: ignore[attr-defined]  # <reason>`
- A library without types gets a `[[tool.mypy.overrides]]` entry in `pyproject.toml` that names its modules and
  gives the reason. Never relax `strict` for the whole project

```bash
uv run flake8 <changed files>
uv run pylint <changed files>
uv run mypy src/ tests/ scripts/
```

A project can wrap these commands in `make` targets, for example `make lint`.

### Linter Configuration

```ini
# .flake8
[flake8]
max-line-length = 120
extend-ignore = E203
```

```toml
# pyproject.toml
[tool.mypy]
strict = true
warn_unused_configs = true

# Libraries without inline types, py.typed marker or a stub package on PyPI
[[tool.mypy.overrides]]
module = ["<untyped_library>", "<untyped_library>.*"]
ignore_missing_imports = true

# Only the TIOBE rules adopted in docs/contributing/CODE-STYLE-PYTHON.md
[tool.pylint."messages control"]
disable = ["all"]
enable = [
    "invalid-name",  # C0103
    "empty-docstring",  # C0112
    "unnecessary-negation",  # C0113, renamed to C0117 in Pylint
    "unidiomatic-typecheck",  # C0123
    "init-is-generator",  # E0100
    "access-member-before-definition",  # E0203
]

[tool.pylint.reports]
score = false
```

## TIOBE Coding Standard Rules

This section lists the rules taken from the
[TIOBE Coding Standard Viewer](https://csviewer.tiobe.com). The rules apply to new and changed code.

Most TIOBE rules for Python are [Pylint](https://pylint.readthedocs.io) messages. C0198, C0199 and W0141 come from
the optional Pylint extensions `docstyle` and `bad_builtin` (Pylint 4.1.3): add the extension to `load-plugins`
before you adopt them. Pylint runs only the rules in this section: to adopt a new rule, add it to `enable` in
`[tool.pylint."messages control"]` in `pyproject.toml`.

```bash
uv run pylint <changed files>
```

### C0103: Invalid Name

- **Pylint message**: `invalid-name`
- **TIOBE level**: 3
- **TIOBE category**: Convention
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=_1XPgxohRfycopqkv-szFQ),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/invalid-name.html)

A name must follow the naming style of its type. The type comes from where the name is assigned, not from the
type of the assigned object.

| Name type | Where it is defined | Style | Example |
| --------- | ------------------- | ----- | ------- |
| Module | Module and package names, same as the file names | `snake_case` | `user_service` |
| Constant | Module-level names bound to a constant value | `UPPER_CASE` | `MAX_ZONES` |
| Class | `class` statements and names bound to classes at module level | `PascalCase` | `ZoneReader` |
| Function | Functions, also nested ones | `snake_case` | `read_zone()` |
| Method | Functions in class bodies, also static and class methods | `snake_case` | `read_zone()` |
| Attribute | Attributes created on instances inside methods | `snake_case` | `self.page_index` |
| Argument | Arguments of any function, also lambdas | `snake_case` | `page_index` |
| Variable | Local variables in function scopes | `snake_case` | `zone_count` |
| Class constant | Enum members and `ClassVar` class variables | `UPPER_CASE` | `MAX_RETRIES` |
| Type variable | Names declared with `TypeVar` | `PascalCase` | `T`, `UserT` |

Do not start a type variable name with `T` followed by a capital letter, and do not end it with `Type`:
`TUser` and `UserType` are invalid.

Bad:

```python
class zone_reader:

    def ReadZone(self, PageIndex):
        return PageIndex


maxZones = 10
```

Good:

```python
class ZoneReader:

    def read_zone(self, page_index):
        return page_index


MAX_ZONES = 10
```

A project sets its deviations from the rule in `[tool.pylint.basic]` in `pyproject.toml` and lists them here.
A common deviation: scripts in `scripts/` that are started by path may use hyphens in the file name, for example
`setup-env.py`:

```toml
[tool.pylint.basic]
# Hyphens: scripts in scripts/ that are started by path
module-rgx = "[a-z_][a-z0-9_-]*$"
```

These names stay as they are and get `# pylint: disable=invalid-name` on their line:

- A name that must match an external API, for example a method of a test double that replaces a `camelCase` method of a library
- A module-level variable that changes at run time, for example `_initialized`: it is not a constant

### C0112: Empty Docstring

- **Pylint message**: `empty-docstring`
- **TIOBE level**: 3
- **TIOBE category**: Convention
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=7H0N889ZQRGKki5FsGVr0Q),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/empty-docstring.html)

A module, class, function or method must not have an empty docstring. A docstring with only whitespace is also
empty. The rule does not require a docstring: if there is nothing to say, leave the docstring out.

Bad:

```python
def read_zone(page_index):
    """"""
    return page_index
```

Good:

```python
def read_zone(page_index):
    """Return the zone of the given page."""
    return page_index
```

### C0113: Unneeded Negation

- **Pylint message**: `unnecessary-negation` (C0117); C0113 `unneeded-not` is its old name
- **TIOBE level**: 5
- **TIOBE category**: Convention
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=EY9EOxJUR3-ly4lKymg5Hw),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/unnecessary-negation.html)

A boolean expression must not contain a negation that is not needed. Two `not` operators cancel each other out,
and a comparison has an opposite operator. Pylint reports a negated comparison only when it knows the types of
both operands, so also check `not a == b` by hand.

Bad:

```python
if not not page_index:
    read_zone(page_index)

if not zone_count == 0:
    read_zone(zone_count)
```

Good:

```python
if page_index:
    read_zone(page_index)

if zone_count != 0:
    read_zone(zone_count)
```

### C0123: Unidiomatic Typecheck

- **Pylint message**: `unidiomatic-typecheck`
- **TIOBE level**: 5
- **TIOBE category**: Convention
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=pPWisS-eQl-zbV_rx6KshQ),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/unidiomatic-typecheck.html)

Check the type of a value with `isinstance(x, Y)`, not with `type(x) == Y` or `type(x) is Y`. A comparison of
`type()` does not accept subclasses, so the code can stop working without an error when a subclass is added.

Bad:

```python
if type(page_index) is int:
    read_zone(page_index)
```

Good:

```python
if isinstance(page_index, int):
    read_zone(page_index)
```

`isinstance()` also accepts subclasses: `isinstance(True, int)` is true. If `bool` must not count as a number, write
it in the condition:

```python
if isinstance(page_index, int) and not isinstance(page_index, bool):
    read_zone(page_index)
```

An exact type check is allowed only when the code needs exactly this type. It gets
`# pylint: disable=unidiomatic-typecheck` on its line and a comment with the reason.

### E0100: Init Is Generator

- **Pylint message**: `init-is-generator`
- **TIOBE level**: 1
- **TIOBE category**: Error
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=DUfyIWjNR0eDPgT423pcCw),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/error/init-is-generator.html)

`__init__` must not contain `yield`. A `yield` makes it a generator, so creating the object fails with a `TypeError`.
Keep the data in `__init__` and put the `yield` in a separate method.

Bad:

```python
class ZoneReader:

    def __init__(self, zones):
        yield from zones
```

Good:

```python
class ZoneReader:

    def __init__(self, zones):
        self.zones = zones

    def read_zones(self):
        yield from self.zones
```

### E0203: Access Member Before Definition

- **Pylint message**: `access-member-before-definition`
- **TIOBE level**: 1
- **TIOBE category**: Error
- **Source**: [TIOBE rule](https://csviewer.tiobe.com/#/ruleset/rule?setid=iXkhI1uSQIqPdB60RVzDiw&status=CHECKED,UNCHECKED&ruleid=yVC3jnmJQYyQydX0xel7Gg),
  [Pylint documentation](https://pylint.readthedocs.io/en/latest/user_guide/messages/error/access-member-before-definition.html)

Assign an instance attribute before you read it, otherwise the code fails with an `AttributeError`. In `__init__`,
assign the attribute also before you call a method that reads it.

Bad:

```python
class ZoneReader:

    def __init__(self, page_index):
        if self.page_index:
            print("page is set")
        self.page_index = page_index
```

Good:

```python
class ZoneReader:

    def __init__(self, page_index):
        self.page_index = page_index
        if self.page_index:
            print("page is set")
```

## References

- [PEP 8 - Style Guide for Python Code](https://www.python.org/dev/peps/pep-0008/)
- [PEP 484 - Type Hints](https://www.python.org/dev/peps/pep-0484/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [The Hitchhiker's Guide to Python](https://docs.python-guide.org/)
- [TIOBE Coding Standard Viewer](https://csviewer.tiobe.com)
- Project-specific requirements in CONTRIBUTING.md
