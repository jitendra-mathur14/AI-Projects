# LinkedIn Easy Apply Assistant (Claude skill)

**Upload your resume, answer a few questions, and Claude finds matching LinkedIn Easy Apply jobs and fills in the forms. You approve the shortlist and confirm every Submit.**

## How it works

| Step | What happens |
|---|---|
| 1 | **Upload your resume.** Claude reads it and shows the profile it found for you to confirm. |
| 2 | **Answer 8 short blocks of questions:** roles, cities, remote / hybrid / onsite, how recent the jobs should be (24 hours, 7, 10 or 15 days), how many to apply to, and the standard Easy Apply answers (experience, current and expected CTC, notice period and so on). |
| 3 | **Claude searches LinkedIn** with your filters and scores each job against your resume. |
| 4 | **You pick from a shortlist.** |
| 5 | **Claude fills each Easy Apply form**, shows you every answer, and submits only when you say yes. |
| 6 | **You get a tracker** of what was applied or skipped and why, plus a profile file, so next time you only answer "what changed". |

## What's in this folder

| File | What it is |
|---|---|
| [`linkedin-easy-apply-assistant.skill`](linkedin-easy-apply-assistant.skill) | The skill, ready to add to Claude |
| [`linkedin-easy-apply-assistant/SKILL.md`](linkedin-easy-apply-assistant/SKILL.md) | The instructions Claude follows (readable version) |
| [`linkedin-easy-apply-assistant/templates/profile-template.md`](linkedin-easy-apply-assistant/templates/profile-template.md) | The profile Claude fills from your answers. Keep your filled copy and upload it next time |
| [`linkedin-easy-apply-assistant/templates/application-tracker.csv`](linkedin-easy-apply-assistant/templates/application-tracker.csv) | Columns of the tracker you get after each run |

**To download a file:** click it, then click the download button (↓) at the top right.

## What you need

- A paid Claude plan with skills turned on
- A browser Claude can control, such as Claude in Chrome
- You logged into LinkedIn yourself in that browser (the skill never asks for your password)

## Install

1. Download `linkedin-easy-apply-assistant.skill` from this folder.
2. Add it to Claude as a skill from Claude's skills settings (upload the file).
3. Start a new chat and say: **"Use the linkedin-easy-apply-assistant skill. Apply to jobs for me on LinkedIn."**

## Please read

- **LinkedIn's User Agreement does not allow automated tools to apply for jobs, and accounts that do it can be restricted.** This skill keeps you in control (you confirm every Submit, at most 20 a run), but you use it at your own risk and are responsible for every application.
- Claude only answers from your resume and your answers. Still, check each summary before you say yes.
- Your resume and answers stay in your own Claude chat. Don't commit your filled profile to a public repo.

## How the reel was made

| Job | Tool |
|---|---|
| Word timings and transcript | Whisper large-v3-turbo |
| Voice clean-up | DeepFilterNet + ClearerVoice-Studio |
| Colour fix, framing, mix | FFmpeg |
| Animated scenes, zooms, callouts | HyperFrames |
| Word-by-word captions | Remotion |

---

Made by **Jitendra Mathur** ([@jituexplains](https://www.instagram.com/jituexplains/)). Free to use and share under the [MIT License](../LICENSE). Keep the credit.
