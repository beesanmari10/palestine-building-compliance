# CodeForm — Technical Limitations and Future Development

## 1. Conditional Regulatory Rules

The current engine represents regulations as fixed numerical
minimums and maximums.

However, building regulations may include exceptions and
conditions that change the applicable limits depending on
project characteristics.

Supporting these provisions requires a more expressive
rule representation, conditional logic and management of
dependencies between rules.

## 2. Regulatory Data Management

Regulations are currently stored in nested Python dictionaries.

This approach is manageable for four residential categories,
but becomes harder to maintain as the number of regulations,
municipalities and amendments increases.

A structured database could support regulatory versioning,
relationships, traceability and jurisdiction-specific rules.

## 3. Manual Data Entry

The prototype relies on users manually entering calculated
building parameters.

Incorrect calculations or misunderstandings of regulatory
definitions may produce misleading results, even when the
software applies its encoded rules correctly.

Future development could investigate automated extraction
of building parameters from structured BIM models.

## 4. Regulatory Interpretation

The current regulatory data is manually encoded from selected
provisions of a building regulation document.

The prototype does not automatically interpret legal text,
resolve conflicting provisions or establish which regulations
are applicable to a particular property.

## 5. Validation and Reliability

Automated tests verify the behaviour of the implemented rule
engine and web application.

These tests do not establish that all applicable regulations
have been encoded or correctly interpreted.

Independent regulatory verification and validation against
real building projects are necessary before practical adoption.

## 6. Software Architecture

The application currently runs as a small Flask application
without persistent project storage or user authentication.

A larger municipal permitting system would require database
design, secure access control, project history, audit trails,
software reliability and integration with existing systems.

## Future Directions

- Conditional rule representation
- Structured regulatory databases
- Regulation version control
- Automated BIM data extraction
- Municipal permitting workflow integration
- Expanded testing and regulatory validation