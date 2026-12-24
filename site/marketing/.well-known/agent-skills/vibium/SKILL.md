---
name: vibium
description: Use Vibium to give an AI agent a real phone (iPhone or Android), drive it over MCP, the CLI or SDKs, test audio end to end, and verify what happened. Also covers the simulated demo phone on vibium.com.
---

# Vibium: real phones for agents

## When to use this skill

- The task needs a real phone: a real number for calls, texts or one-time codes, a real camera, microphone or speaker, or an app that checks it runs on a real device.
- You want to try Vibium first on the simulated demo phone at vibium.com or vibium.com/playground.

## Install and connect

1. `npm install -g vibium`
2. `vibium setup --non-interactive`
3. Add the MCP server: `npx -y vibium mcp` (for example `claude mcp add vibium -- npx -y vibium mcp`).

## Use a phone

- The phone is controlled from the outside: screen capture, touch, keys and two-way audio, with side buttons as an add-on. Nothing is installed on it by default.
- Read the screen from images, the way a person does.
- Record a session when you want evidence; verify it later with Vibium Check.
- Audio check: on the phone, open soundcheck.vibium.dev, run the Mic test, speak with `vibium say`, and confirm with `vibium listen`.

## Demo phone (no install)

The vibium.com home page and Playground register WebMCP tools such as `soundcheck_run`, `messages_send` and `phone_open_app`. The full list is at /webmcp.md.

## Limits

Only for software you own or are authorized to test. No scraping, account farming, spam or fake engagement.
