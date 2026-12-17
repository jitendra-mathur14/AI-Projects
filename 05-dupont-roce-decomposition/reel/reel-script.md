# Reel script: ROE went up 4 points. It was bad news.

A 50-second reel for Instagram and LinkedIn, recorded as three selfie takes and edited into one. The on-screen column shows what appears beside the speaker at each line.

| Time | What I say | On screen |
|---|---|---|
| 0:00 | So this company's return on equity went up by 4 points, to 18. | Power BI dashboard zooms into the DuPont table; **14% → 18%**, +4 PTS |
| 0:04 | And honestly, when I dug into it, it turned out to be a bad news. | Net margin column highlighted as falling; **BAD NEWS?** stamp |
| 0:07 | Let me show you how I built the dashboard that proves it. | Full dashboard, its 5 visuals outlined |
| 0:10 | So what I did was, I gave this whole case to Claude. | Step 1: the problem statement |
| 0:13 | And it provided me 5 years of financial data, | Step 2: the Excel data, FY21–FY25 |
| 0:16 | plus Power BI formulas | Step 3: the DAX measures |
| 0:17 | and the answer key, so that I could check my numbers and verify whether it's right or wrong. | Step 4: ROE vs ROE Check, all 5 years match |
| 0:22 | And then I broke ROE into its parts. | Step 5: ROE = net margin × asset turnover × equity multiplier |
| 0:24 | So look what I found here is, a business was not doing better. The profit was also down. | 3-step bridge: net margin −1.6 pts; **10.6% → 9.6%** |
| 0:29 | Plus, more and more money is borrowed | Equity multiplier **1.35 → 1.90**, +5.4 pts of ROE |
| 0:32 | and one time share buyback. | FY24 buyback trap: **+0.8 pts** |
| 0:33 | So whenever you see this sort of number rising up, it's always good to look at the breakup. It's always good to break the numbers, | ROE up, ROCE flat at about 18%; **The answer: No.** |
| 0:40 | and this is what I have done with Claude. | Full dashboard: Claude + Power BI |
| 0:42 | If you want to see all these things, you can always go to my GitHub link. All the files, everything is available there. | This folder's files |
| 0:47 | Plus, you can follow me. My name is Jitendra Mathur. Thank you. | Name card: LinkedIn and GitHub |

## Files

- [`cover.jpg`](cover.jpg): the reel cover (1080 × 1920)
- [`captions.srt`](captions.srt): the caption file, for uploading closed captions on LinkedIn

## How the reel was made

Edited with Claude in code: Remotion and FFmpeg, word-by-word captions timed with whisper.cpp, an original piano-and-guitar track that dips under the voice, 60 fps, Swiss-grid design.
