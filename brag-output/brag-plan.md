# /brag-slim plan: Ladeblik

**What it is:** A free, single-page calculator for Danish EV drivers. You enter your monthly kWh and Clever bill, it works out your real price per kWh and compares it month by month with the providers you choose.
**Who it's for:** Clever One subscribers who wonder whether the flat subscription actually pays off.
**What sets it apart:** It uses your own numbers, needs no account, and your numbers stay in the browser. It can also compare against raw spot price (00–06) charging.
**Visual hook:** "900 kr. for 300 kWh." Is that cheap or expensive? (The README's own example.)
**Real UI to show:** The live app in demo mode (`?demo=1`, its own fictional figures). In January, change the charged kWh from 300 to 200, and the result flips from green "150,00 kr. billigere" to red "200,00 kr. dyrere".
**Tone:** `default`, leaning polished. Dark, cyan-lit, like the app.
**Share caption:** Ladeblik: see what you actually pay per kWh with Clever.

## Identity
- Colors from `src/style.css`: bg `#090e15`, card `#111923`, cyan `#2ad8ee`, green `#4ae1ac`, red `#ff8b92`, text `#f4f7fb`, muted `#9cabbc`.
- Font: Inter 400/700 (the project's own woff files).
- Logo `src/mark.svg`, hero car `src/id3.webp`.
- Language: Danish, the product's own language and copy.

## Data
Every number on screen comes from the app's built-in demo data, which is fictional. No personal data.

## Music
120 BPM (one beat = 0.5s, one bar = 2s), A minor (Am–F–C–G). Every cut and keystroke falls on the beat grid, counted from frame 0.

## Storyboard (22s, 30fps, 1920×1080)
| Time | Scene | On screen | Sound |
|---|---|---|---|
| 0–3 | Hook | "900 kr. for 300 kWh." then, in cyan, "Billigt eller dyrt?" | Pad and pluck arpeggio, filtered |
| 3–6 | Reveal | Ladeblik mark + wordmark, "Kan Clever betale sig?", car image glowing on the right | Kick enters, soft whoosh on the cut |
| 6–10 | Highlight 1 | Real app. Camera pushes from the top of the page into the summary card (2,89 kr./kWh). Caption: "Se din reelle kWh-pris." | Full drums + bass from 6s |
| 10–15 | Highlight 2 | Camera glides to January's row. The kWh field is selected and retyped 300 → 200 on 8th notes (11.0–11.75). Result flips from green to red. Caption: "Ret et tal. Se forskellen med det samme." | Pitched key clicks, a chime on the flip |
| 15–18 | Highlight 3 | Camera glides to the comparison panel (Rå elpris, Lynladning, Fast pris). Caption: "Sammenlign med de udbydere, du vælger." | Groove continues |
| 18–22 | Outro | Mark + "Ladeblik", "Ingen konto. Dine tal bliver i browseren.", URL `cleverudregn.dll.wtf` | Final chord rings out |

Transitions: dip through the background at 3, 6 and 18. Inside the app (6–18) the camera moves continuously and captions are staggered: the old one leaves before the new one arrives.
