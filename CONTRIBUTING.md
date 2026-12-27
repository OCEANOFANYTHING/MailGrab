# Contributing to MailGrab

Thanks for looking. You can help without writing Python: try MailGrab on your system, report a page where it misses an address, fix a sentence in the guide.

## Find something to do

- [Good first issues](https://github.com/OCEANOFANYTHING/MailGrab/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22): small, with the place to start and how to test them.
- [Help wanted](https://github.com/OCEANOFANYTHING/MailGrab/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22): bigger, or needs hardware we don't have.
- Found a bug or have an idea? [Open an issue](https://github.com/OCEANOFANYTHING/MailGrab/issues/new/choose) before you write a lot of code, so nobody builds something that can't be merged.

To take an issue, write "I'll take this" in it. It is yours for 14 days. After that somebody else may ask for it. If you get stuck, say so in the issue. That is fine, and it helps the next person.

## Set up

You need [Python](https://www.python.org/downloads/) 3.11 or newer.

```bash
git clone https://github.com/<you>/MailGrab
cd MailGrab
python install/install.py
python test_mailgrab.py
```

The tests start their own small website on your computer, so they need no internet.

| You are changing | File | Run before you open a pull request |
| --- | --- | --- |
| The crawler, its options and its output files | `MailGrab.py` | `python test_mailgrab.py` |
| The MCP server for AI agents | `mailgrab_mcp_server.py` | `python test_mailgrab_mcp.py` (needs internet) |
| The installer | `install/` | `python install/install.py` in a new virtual environment |
| Guide | the [wiki](https://github.com/OCEANOFANYTHING/MailGrab/wiki) | send the new text in an issue; the wiki takes no pull requests |

The automatic checks run the installer and `test_mailgrab.py` on Linux and Windows. How the program is built is in [`CLAUDE.md`](CLAUDE.md); what was left out on purpose, and why, is in [`TODO.md`](TODO.md).

## Open a pull request

1. Fork the repository and make a branch in your fork.
2. Change one thing per pull request. Small ones get reviewed first.
3. Add or change a test when you change behaviour.
4. Fill in the short form that opens with the pull request.

A few rules keep the tool safe:

- MailGrab follows robots.txt unless the user says otherwise. That default stays.
- We take no changes that get around a login, a CAPTCHA or a block, and none that send email.
- A page we read can be hostile. It must not be able to start a program, write outside the output files or keep the crawl busy for ever.
- Tests use addresses that can't exist, such as `name@acme.test`. Never put a real person's address in an issue, a test or a screenshot.
- `requirements.txt` lists only what the code imports itself. A new package needs a reason in the pull request.
- AI tools are fine. Say that you used one, read every line yourself and test it. We close pull requests that nobody has run.

## What happens next

1. The first time you contribute, a maintainer starts the automatic checks by hand.
2. We read the change and try it.
3. We answer within 7 days, with a yes, with questions, or with a no and the reason.
4. Every merged pull request becomes one commit on `main`, so a change that causes trouble can be taken out again without touching the others.
5. Your change ships in the next release, and the release notes name you.

## Credit

There is no money in this today. What you get is credit, for code and also for testing, translation and documentation: in the release notes, in the contributors list in the [README](README.md#contributors), and on the [ScriptXeno](https://scriptxeno.github.io) blog.

We only list people who say yes. Choose the name and link in the pull request form, and ask us at any time to change or remove them.

## Licence

MailGrab is free under the [MIT licence](LICENSE). By contributing you agree that your work is published under the same licence. You keep the copyright, and there is no agreement to sign.

## Security problems

Please don't open a public issue. Follow [SECURITY.md](SECURITY.md).

## Behaviour

The [code of conduct](CODE_OF_CONDUCT.md) applies everywhere in this project.
