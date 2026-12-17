# Conventional Commit guide

## Subject

Use `<type>(<scope>): <summary>`. Leave out the scope when it adds no useful distinction.

| Change | Type |
| --- | --- |
| New capability or correction | `feat` or `fix` |
| Internal structure or performance | `refactor` or `perf` |
| Tests, documentation or maintenance | `test`, `docs` or `chore` |
| Build or continuous integration | `build` or `ci` |

Name the outcome. For example, `fix(import): preserve timestamps when retrying a batch` tells a reader what a retry now does.

## Body

- Explain the reason for the change and any consequence a future reader needs.
- Group related details as bullets. Include checks when they explain the behavior or a limitation.
- Leave one blank line before the trailer block. Use the [commit example](../SKILL.md#commit-the-work) as the single template for signed commits and attribution.
