<!-- Managed by agent-setup (scripts/sync.sh). Source of truth: repo root CLAUDE.md.
     Do not edit the synced copy (~/.claude/CLAUDE.md) — the next sync overwrites it
     after backing up the old file to <path>.bak-<timestamp>. -->

# Agent Guidelines

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

## 5. Subagent Models

**Don't let read-only subagents inherit the main model.**

- Searching, reading logs, locating code, running tests → pass `model: "sonnet"` (or `"haiku"` for plain lookups).
- Writing or editing code → keep the main model (omit `model`).

## Visual explanations

For a visual explanation, use Visualize when available. For a beginner, illustrate one concrete example with short labels. For code, prefer a small call tree, component tree, sequence diagram or pseudocode diff. Show only the boundaries and state changes needed to answer the question.

## Browser

- On macOS, use the user's Dia session. Check `curl -s http://127.0.0.1:9222/json/version` first. Connect once with `agent-browser connect 9222`, open a fresh tab with `agent-browser tab new <url>`, use `snapshot -i` and its refs, and close only the tabs you opened. Leave the user's current tab alone.
- If agent-browser fails on a reachable Dia, use the chrome-cdp skill with `CDP_PORT_FILE="$HOME/Library/Application Support/Dia/User Data/DevToolsActivePort"`. Reuse the connection. Project Playwright scripts keep their normal runner.
- If Dia is unreachable, tell the user that `open -a "Dia (CDP)"` offers a relaunch. Fall back to the existing Aside session after reading aside-browser and `aside guide`. Use `aside repl` directly. If neither is available, report the blocker.
- Use another browser, including the T3 browser, only on explicit request.
- On the PC (Ubuntu under WSL), Dia does not exist. Use the dedicated Windows Chrome "Chrome CDP" (own profile in `%LOCALAPPDATA%\ChromeCDP`, launched with remote debugging, so it never shows an "Allow" prompt). Start it from WSL with `schtasks.exe /run /tn "Chrome CDP"` (harmless if it already runs), set `CDP_PORT_FILE=/mnt/c/Users/admin/AppData/Local/ChromeCDP/DevToolsActivePort`, and check with `node ~/.agents/skills/chrome-cdp/scripts/cdp.mjs list`. WSL reaches it because WSL runs in mirrored networking (`networkingMode=mirrored`, since 2026-12-10). Its sign-ins are separate from the user's everyday Chrome: when a site needs a login there, ask the user to sign in once in that window. Do not use the `chrome://inspect` switch of the everyday Chrome: it asks for approval on every tab.
