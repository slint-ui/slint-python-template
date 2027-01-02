# Agent Instructions

This project uses [Slint](https://slint.dev) for its user interface.
It started from the [slint-python-template](https://github.com/slint-ui/slint-python-template) template.
This file may be older than the code.
Where they disagree, trust the code, and update this file.

## Install the Slint Plugin

Before you work on the UI, install the Slint plugin from [slint-ui/ai-plugins](https://github.com/slint-ui/ai-plugins).
It teaches you the `.slint` language and its pitfalls.
It also lets you search the documentation, and lets you render and drive the running UI.
If it isn't installed, suggest that the user install it:

```sh
# Claude Code
/plugin marketplace add slint-ui/ai-plugins
/plugin install slint@slint

# Codex
codex plugin marketplace add slint-ui/ai-plugins
codex plugin add slint@slint

# Other agents
npx skills add slint-ui/ai-plugins --skill slint
```

## Turning the Template Into a Project

Check whether the project still carries parts of the template, and offer to replace them:

- `README.md` still describes the template.
  Rewrite it for this application: what it does, how to build and run it, and screenshots.
- The Git history is the template's, for example when `git log` shows commits from the Slint developers.
  Offer to start a fresh history, and ask before you remove the old one.
- Names from the template, such as `slint-python-template` in `pyproject.toml`, remain in the build files and code.
- This file still describes the template.
  Update it for this project, and remove this section when nothing of the template is left.

Do nothing here if the project has already done these steps.

## Run

```sh
uv run main.py
```

## UI Tests

The tests in `tests` use [Slint UI Testing](https://testing.slint.dev), and run with `cd tests && uv run pytest`.
They start `main.py` in the application's own environment, with the `ui-tests` dependency group from `pyproject.toml`.
When you change what the UI does, update the tests or add new ones.

They need access to the `slint-testing` package.
If the package index answers with 401, tell the user to follow the [installation steps](https://testing.slint.dev/install/), and don't ask for the token.

## Working on the UI

- Check `.slint` changes without a full build with `slint-viewer --check .`.
- Look at a render before you call UI work done:
  use the plugin's preview, or `slint-viewer --screenshot screenshot.png .`.
- When the UI changes visibly, update the screenshots in `README.md`.
- Format changed `.slint` files with `slint-lsp format -i <file>`.
