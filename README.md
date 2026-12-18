# HumanWrite

HumanWrite is a writing and editing skill for **Claude, ChatGPT and Gemini**. Give it rough notes or a draft, tell it who will read the piece and say how much you want changed. It helps you keep your voice and spot claims your evidence doesn’t support.

Imagine you’re writing a project update after a small pilot.

**Draft**

> We are pleased to announce that our pilot was a tremendous success, with 90% of customers loving the new booking form.

**What we actually know**

Twenty customers tried the form. Eighteen completed it without help. Nobody asked whether they liked it.

**HumanWrite**

> Eighteen of the 20 customers who tried the new booking form completed it without help.

The revision keeps the useful result and drops the claim about how people felt.

[Claude](#claude) · [ChatGPT](#chatgpt) · [Gemini](#gemini) · [Example prompts](#example-prompts) · [Developer tools](#developer-tools)

## Get the files

1. While signed in to GitHub, choose **Code → Download ZIP** on this page. You can also [download the repository](https://github.com/HussainEF/humanwrite/archive/refs/heads/main.zip).
2. Extract the download. Open the folder containing this README.
3. Find the [humanwrite](humanwrite/) folder. You should see [SKILL.md](humanwrite/SKILL.md) directly inside it. This is the folder you want to install.

For apps that ask for a ZIP, **compress just the inner `humanwrite` folder**. Open the resulting `humanwrite.zip` and check that it contains `humanwrite/SKILL.md`. GitHub's original download adds an extra folder around the skill.

On Windows, right-click the inner folder and choose **Compress to ZIP file**. On macOS, right-click it and choose **Compress “humanwrite”**.

## Claude

1. In Claude, open **Settings → Capabilities**. Enable **Code execution and file creation** if needed. Some layouts call it **Create and edit files**.
2. Open [Plugins](https://claude.ai/plugins) and choose **Add → Upload plugin**. Select `humanwrite.zip`.
3. Look for HumanWrite under **Your plugins** and make sure it’s enabled. Start a new chat and try the short example below.

If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill** instead.

> Use HumanWrite to make this email warmer. Keep the deadline and give me only the revised email. “You are requested to provide the attendance list by Friday.”

[Claude’s setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [How to package a skill](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## ChatGPT

Already using **Human-Centered & Natural Content Generation**? That’s the original version of this skill. You can keep using it under that name and skip the installation steps.

1. Open **Plugins → Skills** in the sidebar, or open **Skills** directly if it appears there.
2. Choose **Add → Upload from your computer** and select `humanwrite.zip` if the file picker accepts ZIP files. If it asks for a folder, choose the extracted `humanwrite` folder. Review the instructions and finish the upload.
3. Look for **HumanWrite** under **Installed**. Start a chat and ask for it by name. If `@` brings up a list of skills, you can select it there.

> Use HumanWrite to review the paragraph below. Tell me which claims need evidence and which details I should keep. Wait for me to approve changes.

**If your account doesn’t show Skills**, create a [ChatGPT Project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt). Add `SKILL.md` and the writing guides you need from [references](humanwrite/references/) as project files. Open **⋯ → Project settings** and paste this into the instructions field.

> For writing and editing tasks in this project, follow the uploaded SKILL.md. Use the relevant editorial guides by filename. Preserve my facts, qualifications and voice. If I ask for feedback only, leave my draft untouched.

This setup applies inside that project. You can also paste the instructions into a single chat using the [quick fallback](#quick-fallback).

[ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Gemini

1. Open [Gemini](https://gemini.google.com/) on your computer. Choose **Customize → Skills**. If needed, open **More** to find Customize.
2. Select **Create → Upload** and choose the extracted `humanwrite` folder. Check that `SKILL.md` is at the top level.
3. Select **Upload**, review the instructions, then choose **Create**. Keep the skill active if you want Gemini to use it automatically.
4. Type `/` or `@`, depending on the shortcut shown in your account, and select **HumanWrite**.

Try this with a short paragraph you’ve written.

> Use HumanWrite to explain this to a new colleague. Keep the product names and give one example using only the information in my notes.

**If your account offers Gems instead**, open **Settings → Gems → New Gem**. Name it **HumanWrite**, paste the body of `SKILL.md` into **Instructions**, add the writing guides under **Knowledge** and save. Open that Gem when you want to use it.

[Gemini Skills guide](https://support.google.com/gemini/answer/17094296?hl=en) · [Google’s guide to Gems](https://support.google.com/gemini/answer/15146780?hl=en)

## Quick fallback

Open [SKILL.md](humanwrite/SKILL.md) and copy everything from the **HumanWrite** heading onward. Paste it into a chat, followed by your brief and draft. For a specialized task, add the relevant guide as well. The core instructions work on their own. Pasting them into one chat doesn’t install a reusable skill across your account.

## Example prompts

Give HumanWrite three details when you can. Who will read this? What should they understand or do? What must stay exactly as written?

**Get feedback before rewriting**

> Read this proposal as a client deciding whether to approve it. Identify the two places where you’d hesitate and tell me why. Leave the draft unchanged.

**Edit a research summary**

> Rewrite this abstract for a graduate seminar. Keep every citation, sample size and limitation. Flag any causal claim that the study design cannot support.

**Explain something technical**

> Turn these notes into a short setup guide for a first-time user. Use B1 English, keep every command exactly as written and show how to check whether each step worked.

**Keep your own voice**

> Proofread this message. Fix clear mistakes only. Leave my short sentences, local expressions and repeated closing line alone.

**Change the level for one task**

> I usually prefer B2–C1 professional English. For this notice only, use A2 English and keep a formal tone. Preserve the deadline and all exceptions.

You can change the English level at any point. If you prefer everyday words, just say so. If you haven’t set a preference, HumanWrite may ask what feels comfortable or suggest a level based on your writing. That estimate is informal and you can decline it. The intended reader takes priority over your usual setting.

## Developer tools

The paths below assume you have extracted the repository. Copy the inner skill folder, including its contents.

| Tool | Where to put it | How to invoke it |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/humanwrite/` | `/humanwrite` followed by your request |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/humanwrite/` | `$humanwrite` followed by your request |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | From the repository root, run `gemini skills install ./humanwrite` | Check `gemini skills list --all`, then ask Gemini to use HumanWrite |

No API key or Python installation is needed for the writing instructions themselves. If you want to check the files and recorded test results, run the optional checker from the repository root with Python 3.10 or newer.

```bash
python3 humanwrite/scripts/validate.py --self-test
```

On Windows, use `py -3 humanwrite/scripts/validate.py --self-test` if you use the Python launcher.

## How it works

HumanWrite works through seven stages, from understanding the brief and checking evidence to drafting, editing and final review. A quick proofread can go through those checks in one pass. For a research article, the emphasis shifts to source quality, original synthesis and attribution.

- [Example edits](humanwrite/references/examples.md) show when to revise a sentence and when to leave it alone.
- [Writing by format](humanwrite/references/content-type-adaptations.md) covers 13 types of content.
- [Research synthesis](humanwrite/references/research-synthesis.md) and [source inventory](humanwrite/references/research-sources.md) explain the evidence and its limits.
- [Validation report](humanwrite/tests/validation-report.md) separates the original drafts, unedited model outputs and reviewed versions.

**Before you publish**, check important claims against the original sources. HumanWrite can help you credit authors and describe AI assistance accurately. It cannot certify originality, establish who wrote a passage or guarantee a detector result.

*HumanWrite 1.1 · The portable edition of Human-Centered & Natural Content Generation.*
