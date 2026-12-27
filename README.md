<p align="center" width="100%">
    <img width="100%" align="center" src="https://oceanofanything.github.io/MailGrab/MailGrab.png"/>
    <div align="center">
    <a href="https://www.python.org/downloads/" title="Go to Python homepage"><img src="https://img.shields.io/badge/Python-3.11%2B-lemonyellow?logo=python&logoColor=white" alt="Made with Python"></a>
      <img alt="GitHub code size in bytes" src="https://img.shields.io/github/languages/code-size/oceanofanything/MailGrab?style=flat">
  <a href="https://github.com/OCEANOFANYTHING/MailGrab/releases/tag/v2.0.0" title="Go to the v2.0.0 release"><img alt="GitHub Repo Version" src="https://img.shields.io/github/v/release/OCEANOFANYTHING/MailGrab?style=flat&color=brightgreen&label=Version"></a>
  <a target="_blank" href="LICENSE" title="License: MIT"><img src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <a href="https://www.linux.org/" title="Go to Linux homepage"><img src="https://img.shields.io/badge/OS-Linux-blue?logo=linux&logoColor=white" alt="OS - Linux"></a>
  <a href="https://www.apple.com/macos/" title="Go to Apple homepage"><img src="https://img.shields.io/badge/OS-macOS-blue?logo=apple&logoColor=white" alt="OS - macOS"></a>
  <a href="https://www.microsoft.com/" title="Go to Microsoft homepage"><img src="https://img.shields.io/badge/OS-Windows-blue?logo=windows&logoColor=white" alt="OS - Windows"></a>
	<a href="https://oceanofanything.github.io/MailGrab" title="Go to GitHub Pages homepage"><img src="https://img.shields.io/badge/Hosted_with-GitHub_Pages-blue?logo=github&logoColor=white" alt="Hosted with GH Pages"></a>
	<img  src="https://img.shields.io/badge/maintained-yes-blue"  alt="maintained - yes">
	<div><a href="https://oceanofanything.github.io/MailGrab/" title="Go to project documentation"><img src="https://img.shields.io/badge/view-Documentation-blue?style=for-the-badge" alt="view - Documentation"></a></div>
	<div><a href="https://ndcompany.in/open-source/mailgrab" title="Go to the MailGrab project page on ndcompany.in"><img src="https://img.shields.io/badge/view-Project_Page-blue?style=for-the-badge" alt="view - Project Page"></a></div>
   </div>
</p>

<p align="center">
  🚀 <strong><a href="https://github.com/OCEANOFANYTHING/MailGrab/releases/tag/v2.0.0">MailGrab v2 Is Here</a> — Packed With More Firepower:</strong> Concurrent Crawling, An MCP Server For AI Agents (Claude, Copilot, Cursor, Codex), <code>robots.txt</code>-Aware Crawling, Email De-Obfuscation, MX Validation, Resume/Append Modes, And A Lot More. See The <a href="https://github.com/OCEANOFANYTHING/MailGrab/releases/tag/v2.0.0">Release Notes</a> For The Full Rundown.
</p>

<div>
  <strong>Just Provide URLs, And It Will Harvest Emails From Those Urls. Not Only One URL , It Will Automatically Find _SubURLs_ From Given URL. It Can Also Find Emails From Thousands Of URLs At One Time. Dont Have Time To Copy All Emails? No Worry! It Will Save All Emails And Harvested URLs In Saperate Text Files. Emails Will Be Saved In *`_emails.txt`* And Scrapped URLs Will Be Saved In *`_scrappedUrls.txt`*. You Can Provide A Huge List Of URLs To Be Scanned. <a href="https://scriptxeno.github.io/posts/mailgrab-the-ultimate-email-scraper/">Read Full Article On This</a></strong>
</div>



##  requirements

  

- Python 3.11 Or Newer ([Download](https://www.python.org/downloads/))

- Windows/Linux/Mac

- Pip3

- Internet Connection (Obviously😜)

##  Installation

Clone The Repo From Official Page Of **OCEAN OF ANYTHING OFFICIAL** And Change Directory To MailGrab

```shell
git clone https://github.com/oceanofanything/MailGrab
cd MailGrab
```

###  Windows

```shell
python install/install.py
```

###  Linux And Mac

Install Into A Virtual Environment. You Don't Need Root Or Sudo, And Most New Linux Systems Refuse To Install Packages Outside One.

```shell
python3 -m venv .venv
source .venv/bin/activate
python install/install.py
```

Run `source .venv/bin/activate` Again Whenever You Open A New Terminal.

The Installer Just Runs `pip install -r requirements.txt`, So You Can Type That Yourself Instead. If Something Can't Be Installed, It Says So And Stops.

###  Start It

##### For Windows

If You Are On Windows Machine, You Can Just Run `windows.bat` File To Start The Program Directly.

You Can Also Do It Manually-

Just Open Powershell Or Command Prompt And Then Type Following Command

```
python MailGrab.py
```

##### For Linux

For Linux Users, You Just Have To Type The Same Thing To Terminal.

Just Open Terminal And Type The Following Command

```
python MailGrab.py
```

## Usage

MailGrab Is An Easy To Use, User Friendly, Cross Platform And Reliable Tool

### Interactive Mode

Just Run It And Answer The Prompts:

```shell
python MailGrab.py
```

After Launching MailGrab Just Input Url And It Will Automatically Do It's

Work. It Will List All Emails And SubUrls In Terminal, Crawling Concurrently, Respecting `robots.txt` By Default.

> ## !ProTip

You Can Provide A Huge List Of Urls In A File Named `_inputUrls.txt`

. It Will Automatically Detect The File In Current Directory And Will Harvest From The Emails One By One!

***~~This Is A Sicret Please Dont Tell It To Anyone!~~***

### Non-Interactive / Scripted Mode

Every Prompt Has A Matching CLI Flag, So MailGrab Can Run Headless In A Script Or CI Job With No Input At All:

```shell
python MailGrab.py --url https://example.com --depth 20
```

Some Of The Most Used Flags:

| Flag | What It Does |
|---|---|
| `--url` / `--depth` | Skip The Interactive Prompts |
| `--input <file>` | Use A Custom Seed-Url File Instead Of `_inputUrls.txt` |
| `--concurrency <n>` | How Many Pages To Fetch At Once |
| `--same-domain` | Don't Wander Off The Seed Url's Own Domain |
| `--use-sitemap` | Also Seed The Crawl From `sitemap.xml` |
| `--verify-mx` | Drop Emails Whose Domain Has No Mail Server |
| `--append` / `--resume` | Keep Building On A Previous Run Instead Of Starting Over |
| `--quiet` | Print One JSON Summary Line Instead Of The Banner/Console Output |

Run `python MailGrab.py --help` To See Every Flag.

### Output Files

MailGrab Saves Its Findings In The Current Directory Every Run:

- `_emails.txt` / `_scrappedUrls.txt` — Plain Text Lists (The Classic Format)
- `_emails.csv` — Spreadsheet-Friendly, One Row Per Email With The Url It Was Found On
- `_results.json` — Everything In One Structured File (Emails, Urls, Sources, Social/Contact Links) — Also What `--append`/`--resume` Read Back
- `_MailGrabLog.txt` — A Debug Log Of The Run

### Want The Full Picture?

MailGrab Has Grown A Lot Of Knobs — Concurrency Tuning, Rate Limiting, `robots.txt`/`Crawl-delay` Handling, De-Obfuscation, Proxy Support, And More. Every Feature, Every Flag, Every Environment Variable, And What's Actually Happening Behind The Scenes Is Documented In The **[GitHub Wiki](https://github.com/OCEANOFANYTHING/MailGrab/wiki)**.

### Use MailGrab As An MCP Server

MailGrab Also Ships An MCP ([Model Context Protocol](https://modelcontextprotocol.io/)) Server (`mailgrab_mcp_server.py`), So AI Coding Agents Like Claude, GitHub Copilot, Cursor, Or Codex Can Call MailGrab As A Tool Instead Of You Shelling Out To It By Hand. Each Call Runs `MailGrab.py` As Its Own Subprocess In A Private Temp Directory, So Concurrent Tool Calls Never Corrupt The Agent's Stdio Stream Or Clobber Each Other's Output Files.

![MailGrab MCP server request flow: an AI agent calls the MCP server, which spawns MailGrab.py as a subprocess, which crawls the target website over HTTP(S); results flow back up the same chain.](docs/images/mcp-architecture.png)

```shell
python mailgrab_mcp_server.py
```

See The **[GitHub Wiki](https://github.com/OCEANOFANYTHING/MailGrab/wiki)**'s "MCP Server" Page For How To Point Your Agent Of Choice At It.

## Contributing

Bug reports, testing, documentation and code are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) shows how to start, and the [good first issues](https://github.com/OCEANOFANYTHING/MailGrab/contribute) say where to begin and how to test.

## Contributors

People who have helped, listed with their permission. The list starts empty: [be the first](CONTRIBUTING.md).

# Attribute

## This Tool Mail Grab Is Made ***By OCEAN OF ANYTHING*** (***Nakshatra Ranjan Saha***)

Nakshatra Ranjan Saha Is The Founder Of [N&D Co.](https://ndcompany.in/), A Brand And Growth Agency In Kolkata, India. MailGrab's Project Page, With Its Versions, Releases And Responsible Use Notes, Is At **[ndcompany.in/open-source/mailgrab](https://ndcompany.in/open-source/mailgrab)**.
