# LinkedIn Easy Apply Assistant: Claude Skill

**Upload your resume, answer a few questions, and Claude finds matching LinkedIn Easy Apply jobs and fills in the forms, with you confirming every Submit.**

The skill asks its questions one short block at a time, searches LinkedIn with your filters, scores each job against your resume, and gives you a shortlist to approve. It saves your answers in a profile file, so next time it only asks what has changed.

![Claude asks for your resume](screenshots/1-resume-upload.jpg)

## What's in this folder

| File | What it is |
|---|---|
| [`linkedin-easy-apply-assistant.skill`](linkedin-easy-apply-assistant.skill) | The skill, ready to add to Claude |
| [`linkedin-easy-apply-assistant/SKILL.md`](linkedin-easy-apply-assistant/SKILL.md) | The instructions Claude follows, as readable text |
| [`linkedin-easy-apply-assistant/templates/profile-template.md`](linkedin-easy-apply-assistant/templates/profile-template.md) | The profile Claude fills from your answers. Keep your filled copy and upload it next time |
| [`linkedin-easy-apply-assistant/templates/application-tracker.csv`](linkedin-easy-apply-assistant/templates/application-tracker.csv) | Columns of the tracker you get after each run |
| [`screenshots/`](screenshots/) | Pictures of the skill running |

**To download a file:** click it, then click the download button (↓) at the top right.

> **You stay in control.** The skill never asks for your LinkedIn password, never invents experience, and asks before every Submit.

## What you need

- A paid Claude plan with skills turned on
- A browser Claude can control, such as Claude in Chrome
- You logged into LinkedIn yourself in that browser

## How to use it

1. **Add the skill.** Download `linkedin-easy-apply-assistant.skill` and add it to Claude from Claude's skills settings.
2. **Start a chat.** Say: *"Use the linkedin-easy-apply-assistant skill. Apply to jobs for me on LinkedIn."*
3. **Upload your resume.** Claude reads it and shows the profile it found for you to confirm.
4. **Answer the questions.** Eight short blocks:

| Block | Claude asks |
|---|---|
| 1 Resume | Upload your resume; any other resume for other roles |
| 2 Roles | Job titles, keywords to include or avoid, seniority, full-time or contract |
| 3 Location | Cities, remote / hybrid / onsite, relocation |
| 4 Search filters | How recent (24 hours, 7, 10 or 15 days), Easy Apply only, companies to skip |
| 5 Volume | How many applications this run, minimum match with your resume |
| 6 Standard answers | Experience, current and expected CTC, notice period, qualification, contact details |
| 7 Surprises | What to do when a form asks something new; cover letter or not |
| 8 Approval | Review a shortlist before applying |

5. **Pick from the shortlist.** Claude shows the matching jobs with a match score and reason. Reply "all" or the numbers you want.
6. **Confirm each Submit.** Claude fills each Easy Apply form, shows you every answer, and submits only when you say yes.
7. **Keep the tracker and profile.** You get a tracker of what was applied or skipped and why, and a profile file to upload next time.

| | |
|---|---|
| ![Questions: roles](screenshots/2-questions-roles.jpg) | ![Questions: search filters](screenshots/3-questions-search-filters.jpg) |
| ![Easy Apply form questions](screenshots/4-easy-apply-form.jpg) | |

## Before you use it

LinkedIn's User Agreement does not allow automated tools to apply for jobs, and accounts that do it can be restricted. This skill keeps you in control (you confirm every Submit, at most 20 a run), but you use it at your own risk and are responsible for every application. Check each summary before you say yes, and don't commit your filled profile to a public repo.

---

Made by **Jitendra Mathur**. Free to use and share under the [MIT License](../LICENSE) — keep the credit.
