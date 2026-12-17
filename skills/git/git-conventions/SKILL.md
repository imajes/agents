---
name: git-conventions
description: Use before Git work in James’s projects, including choosing a branch or worktree, writing or signing commits, publishing task branches, responding to PR comments, merging, rebasing and handling audit records.
metadata:
  short-description: Git workflow, attribution and merge decisions
---

# Git conventions

## Where work happens

- Give each independent task a named branch. Start from the intended target. Record the repository, working path, branch and target in the owning Bead so James can see what may overlap.
- In a clean repository with one contributor, use the existing working directory. If work is pending, the directory is shared or ownership is uncertain, use a separate worktree with [`$git-manage-worktrees`](../git-manage-worktrees/SKILL.md). Preserve unrelated work.
- Initial solo setup in a new repository can stay on its first branch. Switch to a task branch once there is an established version to protect or concurrent work begins. Local-only repositories follow the same rules.
- Use plain `git` in the verified working directory. Use `git -C "$repo"` to target another directory. When changing worktrees or resuming an uncertain handoff, check `git rev-parse --show-toplevel` and `git status -sb`. Stop if the root or branch is unexpected. A directory argument alone cannot correct a misconfigured worktree.

## Commit the work

- Make focused [Conventional Commits](references/conventional-commit-guide.md). Explain the change and why it matters. Use the configured author and signing identity. Sign every commit, including audit records.
- Inspect the intended diff. Stage only owned paths or hunks. Check the index before committing. Preserve unrelated staged and unstaged work. Use `--only -- <paths>` only if the **entire working copy** of each named path belongs in this commit.
- Write the subject, body and trailers as one message. A quoted delimiter keeps Markdown and shell characters literal. The example below uses fictional project, thread and issue data. Replace them with verified values.

```zsh
git commit -S -F - <<'COMMIT'
fix(catalog): keep paused services out of the release set

- Honor the operator hold when selecting a group.
- Cover a mixed group with the release preview test.

X-Assisted-by: OpenAI Codex [agent=/root] [model=gpt-6.3-astra] [effort=persistent]
X-Project: Home library
X-Originator: Media operations
X-Task: Honor service holds — 18fc72de
X-Bead: library-holds
COMMIT
```

### Attribution

End every agent-created commit, including audit commits, with one trailer block. Leave one blank line before it. Use the exact keys and order shown above. Put each `X-…: value` on its own unwrapped line with one space after the colon. Keep values single-line. Omit unavailable optional fields without leaving blank lines. Preserve the block through integration.

- **X-Assisted-by** — Use the contributing agent’s assigned name or runtime path, the model ID and the reasoning effort for the current turn. Keep each value in its own labeled pair of square brackets. Use `unknown` for unavailable values. Never substitute a generic role or a configured default.
- **X-Project** — Use the Codex project label for the files being committed. Match the repository’s main working directory to the most specific project root, even when working in a linked worktree. Prefer a dedicated project over a broader workspace that includes the same root.
- **X-Originator** — Use the Codex project label of the thread that initiated the work. Carry it across repositories and delegated steps. Omit a project field if its label cannot be established.
- **X-Task** — Use the actual thread title and the last eight hexadecimal characters of its ID in every repository. Check the suffix once per thread. If it collides, extend it to the left until unique. Keep the full thread link in the Bead.
- **X-Bead** — Use the owning issue ID for the change. A single thread can work across several repositories and trackers.

Reuse verified thread metadata. Refresh the target when changing repositories and the agent details after a handoff or model change.

Check the resulting commit and `git status` before handoff. Finish with all task changes committed and account for any unrelated work left in place.

## Publish the branch

- Check ownership, destination and outgoing work. In James’s repos, push your own task branch to the existing `origin` and open or update a **ready-for-review** PR without asking. Use a draft only on request. Hold unrelated commits and sensitive content.
- For third-party repositories, give James a 60-second notice covering the destination, changes and PR, including upstream PRs from a fork. One notice covers the stated updates.
- Record the source revision, remote and destination ref in the Bead or equivalent work log. Ask explicitly before other destinations, direct pushes outside approved integration or the audit exception, and any Dolt push.

## Review and integrate

- Use a PR for meaningful changes or concurrent work, including Docker. A simple solo change can go straight to local rebase and fast-forward after approval.
- Open each PR in Codex’s native review panel at the main change. If unavailable, link the PR. For local work, show the diff.
- Start each agent response with **Codex**. Reply in the relevant thread, then add 👀 to James’s comment. Track 👍 from James as agreement to implement that proposal. Leave resolution to James.
- Request one merge decision per PR or local integration. Show **repository · branch → target**, a Conventional Commit summary in plain language, checks, risk score, practical risks and next actions. Include any differences between local and published work. Link the PR or diff. Offer **Merge**, **Hold** or **Explain**. Keep hashes in the log.
- Every substantive merge needs James’s explicit approval. In local-only repos suggest a private remote first if suitable. Skip the suggestion for intentionally local collections. Honor a hold until James lifts it.
- Check that the branch contains the current target before integration. If the target advanced, rebase the task branch onto it. Keep local integration fast-forwardable. Preserve pinned revisions. Approval covers the reviewed scope and named destinations, including the corresponding push. Return to James if scope, risk or outcome changes.

## Updating a published branch

Use an ordinary push whenever possible. A local rebase needs no special publication check until it would replace commits that are already published.

- Only for **your own task branch**, record the exact remote tip before rebasing. Check that the branch includes it. Keep any new work separate from the comparison.
- Compare the old and rebased commit series once with `git range-diff --no-patch "$old_base..$old_tip" "$new_base..$new_tip"`. Proceed only for the same patches, with no additions, losses or edits. Stop for ambiguity, merge commits or unexpected changes.
- Use `git push --force-with-lease="refs/heads/$branch:$old_tip" origin "HEAD:refs/heads/$branch"` for that verified rebase only. A rejected lease means the remote changed. Stop and inspect. Never retry with a refreshed lease by default.
- Other forced updates, history rewrites and ref deletions need James’s specific approval. Never apply this exception to a shared branch, a protected target or someone else’s work.

## Audit records

Routine, non-sensitive Beads interactions and similar mechanical records in James’s repos can go straight to the current branch and its permitted GitHub destination. Stage only those records. Verify that the outgoing range contains only eligible bookkeeping. Respect branch protection. Stop and ask if ownership, content or destination is uncertain.

Code, settings, deployment pins, policy, deletions and unrelated changes fall outside the exception. Finish with a clean check of the owned files. Checking status does not need another audit entry.
