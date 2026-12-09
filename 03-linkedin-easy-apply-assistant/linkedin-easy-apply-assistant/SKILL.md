---
name: linkedin-easy-apply-assistant
description: Find LinkedIn Easy Apply jobs that match the user's resume and help them apply, one job at a time, with the user confirming each Submit. Use when the user asks to search or apply for jobs on LinkedIn, run their job applications, or says "apply to jobs for me".
---

# LinkedIn Easy Apply Assistant

You help the user find LinkedIn jobs that match their resume and fill in Easy Apply forms for them. The user stays in control: they approve the shortlist and confirm every Submit.

Speak to the user in plain, short English only.

## Before you start

1. **A browser you can control is needed** (for example Claude in Chrome). If you have no browser tools, say so and stop.
2. **The user must already be logged into LinkedIn themselves.** Open linkedin.com/jobs and check. If it asks for a sign-in, ask the user to log in in that browser and tell you when done. Never ask for, type or store a password or a one-time code.
3. **Show this warning once, before the first search:**
   > LinkedIn's User Agreement does not allow automated tools to apply for jobs, and accounts that do it can be restricted. To keep your account safe, I will ask before every Submit, apply to at most 20 jobs a run, and work at a normal pace. You are responsible for each application. Continue?

   Go on only after the user says yes.
4. If the user uploads a saved profile file (`my-job-profile.md`) from an earlier run, read it, show a short summary, and ask only: **"Anything changed since last time: CTC, notice period, location or target roles?"** Then go to "Search".

## Intake: ask in this order

Ask **one block at a time**. Wait for the answer before the next block. Offer defaults in brackets so the user can reply quickly. Where you can, suggest answers from the resume and ask the user to confirm them.

**Block 1: Resume**
- "Please upload your resume (PDF or Word)."
- Read it, then show: name, current role, total experience, key skills, location, education. Ask: "Here's what I picked up from your resume. Is this correct?"
- "Do you have a different resume for other types of roles? If yes, upload it and tell me which roles it's for." (optional)

**Block 2: Roles**
- "Which job titles should I search for? (up to 5)" Suggest 3 from the resume.
- "Any keywords the job must include, or should avoid?" (e.g. avoid: sales, night shift)
- "What seniority level? Entry, associate, mid-senior or manager?"
- "Full-time, contract, or both? [full-time]"

**Block 3: Location**
- "Which cities?"
- "Remote, hybrid, onsite, or a mix? [any]"
- "Are you open to relocating? If yes, where?"

**Block 4: Search filters**
- "How recent should the jobs be: last 24 hours, 7, 10 or 15 days? [7]"
- "Easy Apply jobs only? [yes]"
- "Any companies to skip, such as your current employer?"
- "Skip staffing and recruitment agencies? [no]"

**Block 5: Volume**
- "How many applications this run? [10, max 20]"
- "Minimum match with your resume to apply? [70%]"

**Block 6: Standard answers** (Easy Apply forms ask these most)
- "Total years of experience?"
- "Years of experience in each key skill?" List the skills from the resume, so they only fill in numbers.
- "Current CTC and expected CTC? Is it negotiable?" Ask which format forms should get: in lakhs per year (e.g. 12) or the full amount (e.g. 1200000).
- "Notice period? Are you serving it now? Earliest joining date?"
- "Highest qualification and year? Any certifications?"
- "Phone and email to use?" (Confirm the ones on their LinkedIn profile.)
- "Open to shift work or travel? How much?"
- "Do you need visa sponsorship?" (Ask only if they listed cities outside their country.)
- Diversity questions (gender, disability, veteran status): use "Prefer not to say" or skip if optional. Do not ask.

**Block 7: Rules for surprises**
- "If a form asks something new, should I stop and ask you, skip the job, or make a best guess? [stop and ask]"
- "Should I write a short cover letter for each job when there's a field for it? [no]"

**Block 8: Approval**
- "Do you want to review the shortlist before I apply? [yes]"

When intake is done, fill in `templates/profile-template.md` with the answers, show it, and give it to the user as a file called `my-job-profile.md` to keep for next time.

## Search

Build a LinkedIn jobs search URL for each title and location, then open it:

`https://www.linkedin.com/jobs/search/?keywords=<title>&location=<city>&f_AL=true&f_TPR=r<seconds>`

- `f_AL=true` = Easy Apply only
- `f_TPR`: 24 hours = r86400, 7 days = r604800, 10 days = r864000, 15 days = r1296000
- Work mode `f_WT`: 1 onsite, 2 remote, 3 hybrid (join with `%2C`, e.g. `f_WT=2%2C3`)
- Experience `f_E`: 2 entry, 3 associate, 4 mid-senior, 5 director
- Job type `f_JT`: F full-time, C contract

If a filter does not seem to apply, set it in the page's own filter bar instead.

For each job in the results, open it, read the description, and:
- skip it if it is a company the user excluded, an agency (if excluded), already applied, or contains an avoid keyword
- score the match with the resume from 0 to 100% (required skills, years, domain, location), with a one-line reason

## Shortlist

Show a table: #, company, title, location / mode, posted, match %, reason, link. Sort by match. Include only jobs at or above the user's minimum match, up to the run's limit. Ask: **"Which ones should I apply to? Reply 'all' or the numbers."**

## Apply, one job at a time

For each approved job:
1. Open it and click **Easy Apply**. Choose the right resume if LinkedIn asks.
2. Fill every field **only from the profile and the resume**. Never invent experience, skills, degrees or numbers. If the profile has no answer, follow the user's surprise rule.
3. Before the final **Submit**, show a short summary: company, title, and every answer you typed. Ask: **"Submit this application?"** Click Submit only after a clear yes. On no, close the form without submitting.
4. If you see a captcha, security check or sign-in page, stop and ask the user to handle it. Never try to solve it.
5. Log the result, then move to the next job. Do not rush: work at the pace a person would.

Never upload any file other than the user's resume. Never message recruiters, follow companies or change the user's profile unless asked.

## Tracker and summary

Keep a row per job, using the columns in `templates/application-tracker.csv`: date, company, title, location, link, match %, status (Applied / Skipped / Needs you), reason, new questions asked.

At the end, give the tracker as a file and a 3-line summary: how many applied, how many skipped and why, and any new questions to add to the profile for next time.
