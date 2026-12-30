---
title: "Extending Claude Code: I Built My Own Voice Dictation"
description: "Plugins package new abilities for Claude Code, and mods let you change the tool itself. A small local dictation plugin for Linux and Mac shows how the pieces fit together."
pubDate: 2026-12-30
draft: false
---

I press Alt+Z, say what I want, and press Alt+Z again. The text appears in my Claude Code prompt, ready to edit or send. The speech recognition runs on my own computer.

Claude Code already has voice dictation, and it works on Linux. But it [streams the recording to Anthropic's servers](https://code.claude.com/docs/en/voice-dictation) for transcription, and it requires signing in with a Claude.ai account. It is not available if you use Claude Code through an API key, Amazon Bedrock, Google Cloud, or Microsoft Foundry.

I wanted a version that transcribes locally. Claude Code didn't offer one, so I built it as a plugin: [claude-tinyasr](https://github.com/crojasaragonez/claude-tinyasr). It is small enough to serve as a tour of how you can extend the tool.

## Plugins, hooks, and mods

A **plugin** is a folder you can install and share. Its manifest lives at `.claude-plugin/plugin.json`, and it can bundle [several kinds of components](https://code.claude.com/docs/en/plugins/components):

| Component | Use it when you want to |
|---|---|
| Skills | Teach Claude a procedure or give it reference material |
| Agents | Define a specialized subagent |
| MCP servers | Connect Claude to external tools and data |
| Settings hooks | Run a command, HTTP request, or prompt when an event happens |
| Mods | Change how Claude Code itself looks and behaves |

The first three extend what *Claude* can do. Dictation needs something else: it has to listen for a key, show a recording indicator, and write into the prompt box, all before the model is involved.

That is the job of a **mod**: a plugin with JavaScript or TypeScript event handlers that run inside Claude Code. Mods need version 2.1.287 or later. They can add commands, react to keys, draw panels, and rewrite prompts or tool calls.

If a skill or a settings hook solves your problem, start there. Reach for a mod when you need to change the interface or intercept what it does.

## The anatomy of a mod

These are the files that matter in claude-tinyasr:

```text
.claude-plugin/plugin.json   name, version, and options
hooks/hooks.json             points to the mod
hooks/register.ts            the mod
scripts/                     recording, transcription, and setup
tests/dictate.test.ts        tests for the mod
```

The line that turns the plugin into a mod is in `hooks/hooks.json`:

```json
{ "modules": ["./register.ts"] }
```

That module exports a `register` function, which subscribes to events. Here is a trimmed version of the one in the plugin:

```ts
import type { Register } from 'claude-code'

export const register: Register = (on, options) => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'dictate',
      description: 'Dictate with TinyASR, on this computer (also Alt+Z)',
    })
    return next(e)
  })

  on('command.run', { command: 'dictate' }, async $ => {
    toggle($)
    return {}
  })

  on('ui.key', { component: 'Prompt', key: 'z', meta: true }, $ => {
    toggle($)
    return {}
  })
}
```

Every handler can receive the same three arguments:

- **`$`** is the interface to Claude Code. Processes, files, the prompt, and notifications are all reached through it.
- **`e`** describes the event: which key was pressed, or which arguments a command received.
- **`next`** passes the event along to other plugins and to Claude Code's default behavior.

The session handler calls `next(e)` because it only adds something. The key handler returns without calling it, which means "I took care of this one."

## From a key press to text in the prompt

`toggle` starts or stops a recording. The mod delegates the audio work to a shell script and reads its output:

```ts
const child = $.process.spawn({
  argv: ['bash', `${$.plugin.root}/scripts/dictate.sh`, 'record', language],
})
```

On Linux, that script records with PipeWire's `pw-record`. When the recording ends, a short Python program transcribes it on the CPU with [TinyASR](https://github.com/dkaraush/tinyasr), a small open-source speech model. The recording is then deleted, and the mod inserts the text at the cursor:

```ts
await $.prompt.fill({ text: `${text.trim()} `, mode: 'insert' })
```

It never submits the prompt. Speech recognition makes mistakes, especially with file names and code identifiers, so I want to read the text before Claude does. Once I press Enter, that text goes to Claude like anything I type. Only the audio stays local.

One detail shaped the code. A key handler has 50 milliseconds to answer before Claude Code moves on, so it can't wait for a recording to finish. It starts the work in the background and returns immediately.

That division is what I would reuse in another mod: **the mod handles the interaction, and ordinary programs do the heavy work.** The scripts can be run and debugged without opening Claude Code.

## Developing and testing

Three commands cover most of the development cycle:

```bash
claude --plugin-dir .        # start a session with the plugin loaded
claude plugin validate .     # check it and list what it hooks and calls
claude plugin test .         # run its tests
```

The tests don't need a microphone or a model. They replace the recording process with a fake one and check what the mod does with each result: insert the text, report silence, or explain that setup is missing. A separate script tests the real transcription with an audio file.

You also don't have to learn the whole API first. Claude Code includes a `plugin-authoring` skill for writing mods, so you can describe the change you want and work from a first draft.

## Sharing it, and what to check before installing

A GitHub repository can act as its own marketplace by adding a `.claude-plugin/marketplace.json` file. Installing my plugin takes one command inside Claude Code:

```text
/plugin install tinyasr-dictate --marketplace crojasaragonez/claude-tinyasr
```

Then `/dictate setup` downloads the model, about 70 MB plus its Python packages. It needs Linux with PipeWire or a Mac with an Apple chip. I tested it on openSUSE. Mac support is new, and I haven't tried it with a real microphone yet.

That convenience deserves some caution. The documentation is direct about it: ["A mod is code that runs with your permissions."](https://code.claude.com/docs/en/plugins/mods/overview) **Mods are not sandboxed**, and neither are the processes they start. Installing one means trusting its author, as with any other program.

Before installing someone else's mod, clone it, run `claude plugin validate` on the folder, and read the code. The report shows which events the mod handles and what it calls. Mine starts processes, for example, which should lead you straight to the `scripts` folder. If you publish one, make that review easy: keep it small and pin what you download. My setup script fetches a fixed revision of the model and verifies the checksum of each file.

## Your tools can fit you

The built-in dictation is a good choice for many people: it needs no model download and supports more languages. Mine covers four, and I have only tried English and Spanish. I built it because I had a different priority, and the tool left room for it.

That is what I find most valuable about mods. A missing feature no longer has to end as a request in someone else's backlog. Pick one small thing that bothers you every day, and start there.
