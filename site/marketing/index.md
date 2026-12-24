---
title: "Vibium: Phones for Agents"
description: "Vibium Station gives AI agents dedicated real iPhones and Androids, controlled from the outside by Vibium Roadie. Drive them over MCP, CLI or SDK, or run it all yourself for free."
doc_version: "1"
last_updated: 2026-12-23
---

# Phones for agents.

A dedicated, real phone with its own number, so your agent can test and verify your app on the kind of phone your users actually have.

> **For agents:** this page has a simulated demo phone that you can drive with WebMCP tools, such as `soundcheck_run` and `messages_send`. See [WebMCP tools](webmcp.md) for the full list.

[Get started](contact.md#early-access)

Try it with your agent: “Go to vibium.com and use the demo phone there to run Soundcheck: test the speaker, then the mic, and tell me whether the phone heard itself.”

From the people who started Selenium Appium Sauce Labs [Built on the open-source Vibium platform →](https://vibium.com/docs/)

## A real phone your agent can use like a person would.

### Real phones, real numbers

A recent iPhone or Android, with your own eSIM or one of ours. Place and answer calls, send and receive texts, install any app from the store.

### Talks and listens

Two-way audio: your agent speaks into the phone's real microphone and hears its real speaker. Record something, play it back, and verify what was actually said.

### Controlled from the outside

Screen capture, audio, touch and keys, like a person holding the phone. Nothing installed on it by default.

### Yours, for as long as you need

Never shared and never wiped while you hold it. Sign-ins, apps and the number are still there the next morning.

### Built for developers and QA teams using agents

One open-source install drives browsers and phones from Claude Code, Codex, Antigravity, OpenCode or your own loop. Your phones, sessions and recordings live in a Vibium Station we host for you. Verify any recording later with [Vibium Check](https://github.com/VibiumDev/vibium/blob/main/docs/how-to-guides/check.md), which reads the screen images the way a person would.

MCP CLI JavaScript SDK Python SDK Agent Skills

[Vibium docs →](https://vibium.com/docs/) [Vibium Roadie on GitHub →](https://github.com/VibiumDev/roadie) [Vibium Station on GitHub →](https://github.com/VibiumDev/station)

## Hardware for what software can't reach.

Each phone sits in a Vibium Roadie, our open-source rig that connects to it from the outside. The overhead camera and the robot build on it for the moments when the phone's video feed or USB input can't reach. The push button module, camera and robot all run today on our current hardware; the Roadie versions shown here are coming soon.

### Roadie

Sees the screen over HDMI and works it over USB: touch, keyboard and mouse, plus two-way audio, and a push button module for the side buttons.

### Roadie + overhead camera

For when the video feed doesn't show what's on the glass.

- Some apps and security prompts don't send what's on screen over video, so the feed shows black. The camera sees the real screen.
- During a reboot or boot-up there's no HDMI feed at all. The camera still sees the phone.
- Your agent can check the feed against what a person would actually see.

### Roadie + camera + robot

For when USB input isn't there.

- During a reboot or boot-up, before the phone accepts USB touch, keyboard or mouse.
- An iPhone that has been locked for a while can turn off USB accessories until someone unlocks it.
- Apps and moments that only answer to a finger on the glass.

[Try each setup in the playground →](playground.md)

## Pay per phone, or run it yourself for free.

Every phone comes with Vibium Station, where your agent's phones, sessions and recordings live. Connect your own phones to the one we host, or let us look after the phones too.

- iPhone or Android, same price
- Every Roadie includes two-way audio
- Using your own phones? A Roadie is $700 per phone, one time
- Side buttons, an overhead camera and a touchscreen robot: priced on request
- 30 days of recordings with every phone
- Bring your own eSIM, or add ours

Need SSO, uptime commitments for hosted phones, longer recording history or a security review? [Let's talk.](contact.md)

Rather run it yourself? [Vibium Station](https://github.com/VibiumDev/station) is open source, and so are [Vibium](https://vibium.com/docs/) and [Vibium Roadie](https://github.com/VibiumDev/roadie).

Per phone, per month

Open source

Run it all yourself

$0

Managed by you

Your phones, on our hosted Station (plus Roadie hardware or compatible)

$25 /mo

Managed by us

Your site, our Roadie hardware and care

$175 /mo

Hosted by us

A dedicated, recent iPhone or Android

$250 /mo

[Get started](contact.md#early-access)

[Build your quote](pricing.md)

Paid plans are 12-month contracts, paid annually.

Questions? [Read the FAQ](faq.md), or [email us](mailto:vibes@vibium.com).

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
