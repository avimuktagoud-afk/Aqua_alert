# AGENTS.md

# AquaAlert - Agent Instructions

## Project Overview

AquaAlert is an IoT-based water quality monitoring and alert system that monitors water quality parameters such as pH, turbidity, temperature, and water level. The system analyzes sensor data in real time and sends alerts when unsafe conditions are detected.

---

## Purpose

The purpose of this document is to guide AI agents and contributors working on the AquaAlert project. Agents should follow these instructions when generating code, documentation, tests, and project updates.

---

## Agent Responsibilities

- Maintain clean and modular code.
- Follow existing project architecture.
- Prioritize code readability and maintainability.
- Ensure accuracy of sensor data processing.
- Preserve alert generation functionality.
- Update documentation when changes are introduced.
- Create tests for new features whenever possible.

---

## Coding Standards

### Python Guidelines

- Follow PEP 8 standards.
- Use meaningful variable and function names.
- Add type hints where appropriate.
- Keep functions focused on a single responsibility.
- Include docstrings for public methods and classes.

Example:

```python
def calculate_water_quality(ph: float, turbidity: float) -> str:
    """
    Determines water quality status.

    Args:
        ph: Water pH value.
        turbidity: Water turbidity level.

    Returns:
        Water quality status.
    """
    pass
```

---

## Project Structure

```text
AquaAlert/
├── backend/
├── frontend/
├── sensors/
├── database/
├── docs/
├── tests/
├── README.md
├── AGENTS.md
└── requirements.txt
```

---

## Backend Guidelines

- Validate all incoming sensor data.
- Handle exceptions gracefully.
- Implement scalable APIs.
- Keep business logic separate from route handlers.
- Log critical system events.

---

## Frontend Guidelines

- Maintain responsive design.
- Display real-time monitoring data clearly.
- Show alerts prominently.
- Ensure accessibility and usability.

---

## Database Guidelines

- Use normalized schemas.
- Prevent duplicate entries.
- Implement indexing where necessary.
- Avoid storing sensitive information in plain text.

---

## Testing Requirements

Before submitting changes:

- Run all unit tests.
- Verify sensor data processing.
- Verify alert generation workflows.
- Verify API endpoints.
- Verify frontend functionality.

Example:

```bash
pytest
```

---

## Security Guidelines

- Never hardcode credentials.
- Store secrets using environment variables.
- Validate all external inputs.
- Sanitize user-provided data.
- Follow secure coding practices.

---

## Documentation Requirements

Update documentation whenever:

- New features are added.
- APIs are modified.
- Database schemas change.
- Dependencies are added or removed.

---

## Commit Message Convention

Use clear and descriptive commit messages.

Examples:

```text
feat: add water level monitoring

fix: resolve sensor calibration issue

docs: update installation instructions

test: add API integration tests
```

---

## Pull Request Checklist

Before creating a merge request:

- [ ] Code compiles successfully.
- [ ] Tests pass successfully.
- [ ] Documentation is updated.
- [ ] No secrets or credentials are committed.
- [ ] Coding standards are followed.

---

## Future Enhancements

- Mobile application integration
- AI-powered water quality prediction
- Cloud monitoring dashboard
- SMS notifications
- WhatsApp alerts
- Historical analytics and reporting

---

## Contact

For project-related questions, contact the AquaAlert maintainers through the repository.

---

## Agent Rule

When generating code for AquaAlert:

1. Prefer readability over complexity.
2. Write secure and maintainable code.
3. Include comments only when necessary.
4. Avoid introducing unnecessary dependencies.
5. Maintain compatibility with the existing project structure.
6. Ensure all new features include appropriate tests.