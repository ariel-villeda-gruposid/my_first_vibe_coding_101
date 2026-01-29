# Project Constitution

## Coding Standards
- **PEP 8 Compliance**: All Python code must follow PEP 8 style guidelines
- **Type Hints**: Required for all function parameters and return types
- **Docstrings**: Mandatory for all modules, classes, and functions using Google-style format

## Architecture Principles
- **API Design Patterns**: RESTful conventions with consistent endpoint naming
- **Separation of Concerns**: Distinct layers for controllers, services, and data access

## Testing Requirements
- **TDD Approach**: Write tests before implementation
- **Minimum Coverage**: Maintain ≥80% code coverage across all modules

## Error Handling Patterns
- **Consistent Responses**: Standardized JSON error format with status codes, messages, and error IDs
- **Validation**: Input validation at API boundaries

## Commit Strategy
- **Task-Based Commits**: One logical task per commit
- **Message Format**: `[TASK_ID] Brief description` with detailed body explaining the change
