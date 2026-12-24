---
title: "Vibium Playground"
description: "A simulated phone on a Vibium Roadie, in your browser. Watch a test run, take over, try the three hardware setups, or let your agent drive it with WebMCP."
doc_version: "1"
last_updated: 2026-12-23
---

# Playground

A phone on a Vibium Roadie, running a test. Watch, pick another, or take over: click the screen to tap, click a side button to press it, drag to swipe or to aim in Slingbot.

> **For agents:** this page has a simulated demo phone that you can drive with WebMCP tools, such as `soundcheck_run` and `messages_send`. See [WebMCP tools](webmcp.md) for the full list.

Adds a robot that taps the glass with a stylus, for when USB input isn't there. [Why three setups?](./#setups)

## Try this with your agent

1. ### Try the demo phone

   No install or phone needed. Paste this into an agent that can use a browser:

   "Go to vibium.com/playground and use the demo phone there: run Soundcheck on the speaker and the mic, then text Vibium for a sign-in code. Tell me whether the phone heard itself, and the code."

2. ### Get a phone

   [Get started](contact.md#early-access), and we'll set up a phone and connect it to your agent.

3. ### Then one prompt does the rest

   Paste this into Claude Code, Codex, Antigravity, OpenCode or your own agent. It installs Vibium, then runs the phone's speaker and microphone end to end with Soundcheck:

   "Install Vibium from github.com/VibiumDev/vibium: run `npm install -g vibium`, then `vibium setup --non-interactive`, and add its MCP server, `npx -y vibium mcp`, to your config. Then, on my Vibium phone, open soundcheck.vibium.dev and run the Mic test: use `vibium say` to speak ‘Come here, Watson’ into the phone's microphone, let the test play the recording back, and use `vibium listen` to check that ‘Come here, Watson’ came out. Tell me what you heard."

   Or add Vibium to your agent yourself:

   Claude Code `claude mcp add vibium -- npx -y vibium mcp`

   Codex `codex mcp add vibium -- npx -y vibium mcp`

   Antigravity `agy mcp add vibium -- npx -y vibium mcp`

   OpenCode `opencode mcp add vibium -- npx -y vibium mcp`

## Ready to give your agent a real phone?

[Get started](contact.md#early-access) [See the hardware](./#setups)

## Sitemap

- [Home](index.md): Vibium Station gives AI agents dedicated real iPhones and Androids, controlled from the outside by Vibium Roadie. Drive them over MCP, CLI or SDK, or run it all yourself for free.
- [Playground](playground.md): A simulated phone on a Vibium Roadie, in your browser. Watch a test run, take over, try the three hardware setups, or let your agent drive it with WebMCP.
- [Pricing](pricing.md): Vibium is priced per phone: free to self-host, $25 a month for your own phone on our hosted Station, $175 for a phone we manage at your site, $250 for a phone we host.
- [FAQ](faq.md): Answers about Vibium Station: real phones versus simulators, how agents control and see the phone, setup, billing, open source, and a glossary of terms.
- [About](about.md): Vibium is led by Jason Huggins, who started Selenium, co-founded Sauce Labs and Appium, and has built robots that use phones since 2011.
- [Support](support.md): Get help with your Vibium phone, connecting your agent, or billing. A person on our team reads every message.
- [Contact](contact.md): Tell us what your agent needs to do on a phone. We reply by email, confirm the details on a short call, and set up your phone by hand.
- [Privacy](privacy.md): How Vibium collects, uses, shares and protects information when you use our website and hosted Vibium Station.
- [WebMCP tools](webmcp.md): the tools an agent can use on the demo phones.
- [AGENTS.md](AGENTS.md): how to install and use Vibium from an agent.
