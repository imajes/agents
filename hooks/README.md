# Agent Lifecycle Hooks

This directory contains user-level lifecycle hooks intended to work across durable agent
workstreams. Each hook is packaged with its runtime entrypoint, client registration examples,
policy documentation, and tests rather than existing as an opaque command in a settings file.

## Available hooks

- **Workstream bootstrap (dormant).** Sets up Git and Beads in new workspaces and primes existing Beads projects. [Registration instructions](./workstream-bootstrap/README.md#codex-registration)

Client-specific settings should point into these packages. The canonical implementation remains
here so behavior can be reviewed, tested, and versioned independently of any one agent client.
