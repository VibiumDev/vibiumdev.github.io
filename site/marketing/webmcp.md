---
title: "WebMCP tools on vibium.com"
description: "The WebMCP tools an agent in your browser can use on the demo phones on the Vibium home page and Playground."
doc_version: "1"
last_updated: 2026-12-23
---

# WebMCP tools

The home page ([index.html](index.md)) and the [Playground](playground.md) each have a simulated demo phone. Both pages register the same 16 tools with WebMCP (`navigator.modelContext`), so an agent in your browser can drive the phone directly. Agents without WebMCP can open the page with a browser tool, such as Vibium, and use the phone by clicking.

The demo phone is a simulation; it shows what driving a real Vibium phone is like. Nothing here touches a real phone, and the request tools only prepare a link to the contact form.

Try: *"Go to vibium.com and use the demo phone there to run Soundcheck: test the speaker, then the mic, and tell me whether the phone heard itself."*

## `phone_get_screen`

Describe what the demo Vibium phone shows right now: screen state, open app, volume, and app details such as the calculator display, message thread or recordings.

No parameters.

## `phone_press_button`

Press a hardware button on the demo phone. power locks the phone to its always-on display, and pressing it again wakes the lock screen; home returns to the home screen.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `button` | string: `power`, `volume_up`, `volume_down`, `home` | yes |  |

## `phone_open_app`

Wake and unlock the demo phone if needed, then open an app.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `app` | string: `calculator`, `camera`, `voice_memos`, `photos`, `messages`, `vibium`, `slingbot`, `browser`, `soundcheck` | yes |  |

## `slingbot_throw`

Play Slingbot: Cupcakes vs. Robots, a slingshot game hidden on the second home screen page of the demo phone. Opens the game if needed (the phone turns to landscape) and throws the next cupcake at the rogue bots. height (1 to 10) sets how steeply it is thrown: 1 is nearly flat, 10 is a high lob. distance (1 to 10) sets how hard: 1 is a gentle toss, 10 is full power. Some cupcakes have a tap ability (blue boosts, candle pops, sprinkle drops heavy sprinkles straight down, mini splits into four); tap_after_seconds (0.1 to 3) uses it that long after the throw. Returns which cupcake was thrown, where it first hit, where the remaining rogue bots stand, the cupcakes left, and the level state. Positions are percent of the screen: across from the left, up from the ground.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `height` | number | yes |  |
| `distance` | number | yes |  |
| `tap_after_seconds` | number | no |  |

## `browser_bot_bulletin`

Use the Browser app on the demo phone, which shows Bot Bulletin, a pretend developer news site. action "list" returns the stories; "open" opens the story at rank; "upvote" toggles an upvote on the story at rank; "back" returns to the list.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `action` | string: `list`, `open`, `upvote`, `back` | yes |  |
| `rank` | integer | no |  |

## `calculator_compute`

Open the Calculator on the demo phone and compute an arithmetic expression such as "12*7" or "(18+4)/2". Shows the result on the phone and returns it.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `expression` | string | yes |  |

## `camera_take_photo`

Open the Camera and take a photo, optionally with a filter and a zoom level from 1 to 4.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `filter` | string: `Normal`, `Warm`, `Cool`, `Mono` | no |  |
| `zoom` | number | no |  |

## `messages_send`

Open Messages and send a text from the demo phone to the Vibium thread. Waits briefly and returns the latest messages, including any reply. Ask for a code to get a one-time code.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | string | yes |  |

## `voice_record`

Open Voice Memos and record for a number of seconds (1 to 10). The demo does not use a real microphone.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `seconds` | number | yes |  |

## `voice_play`

Play a recording in Voice Memos by name, or the most recent one if no name is given.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | no |  |

## `soundcheck_run`

Run Soundcheck on the demo phone. test "speaker" plays a few bars of The Sorcerer's Apprentice through the phone's speaker; test "mic" records the microphone for 6 seconds, then plays back what it heard. Opens Soundcheck if needed and waits for the test to finish. The demo simulates the audio; on a real Vibium phone your agent speaks and listens through the phone's real microphone and speaker.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `test` | string: `speaker`, `mic` | yes |  |

## `vibium_station_overview`

What Vibium Station is: our hosted Station with dedicated real phones for AI agents, what is included, the open-source projects behind it, and links to docs and GitHub.

No parameters.

## `vibium_station_pricing`

Current Vibium prices: per phone, per month, with Vibium Station included. Also links to the pricing calculator.

No parameters.

## `vibium_station_request_phone`

Prepare a request for dedicated Vibium phones. This does not send anything: it returns a link to the Vibium contact form that opens with the request filled in; the user adds their work email and submits it themselves.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `phone` | string: `managed_by_you`, `managed_by_us`, `hosted_by_us` | yes |  |
| `quantity` | integer | no |  |
| `use_case` | string | yes | What the agent or tests will do on the phone. |
| `company` | string | no |  |

## `vibium_station_book_setup_call`

Prepare a request for a setup call with the Vibium team. Does not send anything: returns a link to the contact form that opens with the request filled in; the user adds their work email and submits it themselves.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `topic` | string | no | What the call should cover. |
| `preferred_times` | string | no |  |
| `fleet` | boolean | no | True for 10 or more phones. |

## `vibium_station_docs`

Links to the Vibium docs, the Vibium, Vibium Roadie and Vibium Station repositories, and the Vibium Check guide.

No parameters.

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
