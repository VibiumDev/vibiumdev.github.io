---
title: "Vibium FAQ"
description: "Answers about Vibium Station: real phones versus simulators, how agents control and see the phone, setup, billing, open source, and a glossary of terms."
doc_version: "1"
last_updated: 2026-12-24
---

# Common questions

Can't find your answer? Email [vibes@vibium.com](mailto:vibes@vibium.com) and a person will reply.

## The phones

### Can I just use an iOS Simulator or Android emulator?

For early checks, yes. But a simulator can't take a real call, receive a text on a real number, use a real camera, or pass the checks many apps run for a real device. Vibium is for the work that needs a real phone.

### Why not just buy a phone?

You can, and it's a good way to start. A used Android or iPhone costs a few hundred dollars, and

[Vibium](https://vibium.com/docs/)

,

[Vibium Roadie](https://github.com/VibiumDev/roadie)

and

[Vibium Station](https://github.com/VibiumDev/station)

are open source, so you can drive it from your own desk. What the phone alone doesn't give your agent:

- **A way to see and touch it from the outside.** That takes screen capture, USB input and audio wiring, which is what Vibium Roadie does. Without it, automating a phone usually means developer tooling on the phone itself; on an iPhone that means Xcode and a signed WebDriverAgent.
- **A way for cloud agents to reach it.** Agents in continuous integration (CI) or a cloud sandbox can't see a phone plugged into your laptop. Vibium Station makes it reachable from anywhere.
- **A place to live.** Your agent needs the phone powered, online and unlocked whenever it runs, including overnight while your laptop is closed.
- **A record of what happened.** When driven with Vibium, your agent can record a session whenever it chooses. Recordings are stored in Vibium Station so your team can come back to them and verify them with Vibium Check.

Our hosted Vibium Station gives your own phones that reach and that record. If you'd rather not wire, power and look after the phones either, we can do that too.

### Why not just use a remote KVM?

A remote KVM is a good, inexpensive way to reach a computer's screen, keyboard and mouse over the network. Vibium is built for agents working real phones. Each phone is dedicated, with its own number for calls, texts and sign-in codes. Your agent drives it over MCP, the CLI or the SDKs and can record any session, and with hosted or managed phones we keep the phone and its Roadie running for you. And with the push button module, camera and touchscreen robot, your agent can press the phone's own side buttons, see the real screen and tap the glass, so it can get through a reboot or a locked screen without a person in the room.

### Are these shared devices?

No. Each phone is yours for as long as you keep it. Nobody else uses it, and it isn't wiped between sessions.

### Where are the phones?

Hosted phones are kept at our location in Chicago. For larger enterprise deals, where the phones are kept can be negotiated. Phones we manage stay at your site, and we look after them remotely. Each phone is dedicated to one customer, and only that customer's agents can drive it.

### Which phone models do you have?

Hosted phones are recent iPhones and Androids. If you need a specific model, the newest release, or an older phone your app's users still have, [ask us](contact.md#early-access) and we'll quote it.

### Which setup do I need?

Start with a Vibium Roadie, which covers the screen, touch, keys and two-way audio. Add a push button module for the side buttons, an overhead camera when your agent should check what's really on the screen, or a touchscreen robot for apps that only answer to a finger on the glass. All three run today on our current hardware and are priced on request; the Roadie versions are coming soon. [Tell us](contact.md) what you need. [See the setups](./#setups).

### Does each phone have its own number?

Yes. Each phone has a fixed number, on your own eSIM or on one we provide. It can place and answer calls, send and receive texts, and receive one-time codes.

### Can I test my own app builds?

Yes. Install from the App Store or Google Play, or from TestFlight and other beta channels, the same way you would on your own phone.

## Using it

### How does my agent control the phone?

Through Vibium, over the Model Context Protocol (MCP), the CLI, or the JavaScript and Python SDKs. It works with Claude Code, Codex, Antigravity, OpenCode or your own agent loop. See the [docs](https://vibium.com/docs/).

### How does my agent see the screen?

From images, the way a person does. Vibium captures the screen and your agent reads it with multimodal AI, so it sees what your users see, not an invisible tree of elements that can change under it. [Vibium Check](https://github.com/VibiumDev/vibium/blob/main/docs/how-to-guides/check.md) verifies from those same images, and from recordings. Lower-level access, through Android Debug Bridge (adb) on Android and WebDriverAgent on iPhone, is on our roadmap; Roadie can set that up too.

### Is anything installed on the phone?

Not by default. We control each phone from the outside in, with screen capture, audio, touch and keys, the way a person would. Anything we add later, such as WebDriverAgent for lower-level access or a monitor for CPU, GPU, battery and network use, will be optional.

### Can my agent test voice and audio?

Yes. Audio is live and two-way: your agent speaks into the phone's real microphone and hears what its real speaker plays. That includes live calls over a real carrier. Try asking yours: “On my Vibium phone, open soundcheck.vibium.dev and run the Mic test: use vibium say to speak ‘Come here, Watson’ into the microphone, let the test play it back, and use vibium listen to check that ‘Come here, Watson’ came out.”

### Can a person watch or take over?

Yes. Watch any session live and take over when your agent needs a hand. Your agent can also record a session whenever it chooses, and you can come back to it later and verify it with [Vibium Check](https://github.com/VibiumDev/vibium/blob/main/docs/how-to-guides/check.md).

### How is this different from device clouds like BrowserStack or Sauce Labs?

Device clouds are mostly built for CI: shared pools of phones, short sessions, reset after each test. Agents need a phone of their own.

| Topic | Typical device clouds | Vibium Station |
| --- | --- | --- |
| Session | Usually short; phone reset after each test | Hours to months; sign-ins and apps kept |
| Physical control | Test drivers on the phone, such as XCUITest or UiAutomator | From the outside: screen, touch, keys and two-way audio; nothing installed by default. Side buttons, overhead camera and touchscreen robot available as add-ons. |
| Audio | Often a recorded file played into the app | Live and two-way: your agent speaks into the mic and hears the speaker |
| Live phone calls | Often texts only; check your plan | Your agent places or answers a real carrier call, speaks and listens |
| Private phones | Usually priced through sales | Dedicated phones at a published price |
| Built for | Scripted test suites running in CI | Testing and automation with agents, for developers and QA teams alike |

## Plans and policies

### How does setup work?

Tell us what your agent needs to do. We set up each phone by hand, confirm the details on a short call, and then hand over access.

### How does billing work?

Everything is priced per phone, per month. It's free if you run it all yourself. It's $25 for your own phone on the Station we host, plus a $700 Roadie per phone, one time, unless you build your own. It's $175 for a phone at your site that we look after, and $250 for a phone we host. iPhone or Android, same price. Every paid plan is a 12-month contract, paid annually upfront. See [Pricing](pricing.md) to build a quote.

### What happens when my contract ends?

Paid plans are 12-month commitments. Your agreement covers renewal and early termination. When the contract ends, we factory-reset hosted phones and remove your eSIM. If the number is on a Vibium-provided eSIM, we release it; we never move a number from one customer to another. Roadie hardware for phones we manage comes back to us when the contract ends.

### How long are recordings kept?

30 days, included with every phone. Storage and bandwidth are included, within reasonable use. Longer recording history and extra storage are available on request.

### How does this relate to open-source Vibium?

Same team, same code. The open-source Vibium platform has three parts: [Vibium](https://vibium.com/docs/) lets AI agents use browsers and phones, [Vibium Roadie](https://github.com/VibiumDev/roadie) connects real phones to it from the outside, and [Vibium Station](https://github.com/VibiumDev/station) is the hub that keeps track of devices, runs sessions and stores recordings. Our hosted service is that same Vibium Station, run by us, with real phones attached. The open source stays free. You only pay when we run part of it for you: the Station, and if you like, the phones too.

### Can I host it myself?

Yes. [Vibium](https://vibium.com/docs/), [Vibium Roadie](https://github.com/VibiumDev/roadie) and [Vibium Station](https://github.com/VibiumDev/station) are open source, so you can run your own Station and drive a phone on your own desk. Or let us run the Station for your own phones, and look after the phones too if you'd rather not.

### What can I use it for?

Building, testing and verifying software you own or are authorized to test. It isn't for scraping, account farming, spam or fake engagement, and we review each use before activating a phone number.

## Glossary

### Vibium

Open-source automation and verification for AI agents. It lets an agent use browsers and phones over MCP, the CLI or the JavaScript and Python SDKs.

### Vibium Station

The hub: it keeps track of which phones are online, streams their video, audio and input to your agents, and keeps sessions and recordings. It's open source, and it's also what we host for you.

### Vibium Roadie

The open-source rig around each phone. It connects to the phone from the outside: screen capture over HDMI, touch and keys over USB, and two-way audio.

### Push button module

The part that presses the phone's physical side buttons. Available on our current hardware; the Roadie version is coming soon.

### Overhead camera

A camera above the phone that sees the real screen, for when the video feed shows black or there is no feed. Available on our current hardware; the Roadie version is coming soon.

### Touchscreen robot

A robot that taps the glass with a stylus, for when USB input isn't there, such as during boot-up. Available on our current hardware; the Roadie version is coming soon.

### Vibium Check

Verifies what happened in a session from the screen images and recordings, the way a person would see it.

### Managed by you, managed by us, hosted by us

The three paid options: your own phones on the Station we host; phones at your site that we look after; and phones we host in our facility.

### MCP

Model Context Protocol: the standard way agents connect to tools like Vibium.

### WebMCP

Lets an agent in your browser use a web page's tools directly. The demo phones on this site support it.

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
