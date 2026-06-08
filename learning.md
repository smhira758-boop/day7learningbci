day7 
recalled the theory and some practise fro same thing as was in the long 6 days 
here's those
SS
# Week 1 Theory — Neurotech / EEG Basics

## What EEG is
- EEG measures the brain's electrical activity (brainwaves).
- Signals are tiny (microvolts) because: the source (neurons) is tiny,
  and the signal weakens passing through skull + skin to reach the electrode.
- Electrodes sit ON the scalp. The skull/skin between brain and electrode
  is what weakens the signal.

## Channels & Sampling Rate
- Channel = one electrode = one recording point on the scalp.
  (Like one microphone on one spot of the brain.)
- Sampling rate = how many snapshots per second.
  Example: 600 Hz = 600 snapshots every second.

## The 5 Brainwaves (slowest → fastest)
| Wave  | Frequency  | Mental state            |
|-------|-----------|-------------------------|
| Delta | 0.5–4 Hz  | Deep sleep              |
| Theta | 4–8 Hz    | Drowsy, meditation      |
| Alpha | 8–13 Hz   | Relaxed, calm, awake    |
| Beta  | 13–30 Hz  | Focused, alert thinking |
| Gamma | 30–100 Hz | Peak focus, problem-solving |

Rule of thumb: slow waves = smooth = calm/sleep.
Fast waves = jagged ("ghizi mizi") = active/focused.

## Bandpass Filter
- Keeps only a chosen frequency range, removes the rest.
- Needed because raw EEG is full of noise (muscle, power line, heartbeat).
- Example: filter(8, 13) keeps only alpha.

## Frequency vs Power (keep these SEPARATE)
- Frequency = HOW FAST a wave is (cycles per second / Hz).
- Power = HOW STRONG / how much of that wave is present.
- On a PSD graph: left-right = frequency, up-down = power.

## The 1/f Pattern
- Natural rule: lower frequency = more power.
- That's WHY delta (slowest) almost always has the highest power,
  and gamma (fastest) has the lowest.
- This is a separate idea from "what power is" — it explains
  WHY some bands are naturally stronger.

## The Delta Trap (important!)
- Because delta always has the most power (1/f), a naive
  "biggest band wins" detector would say SLEEPING for everyone,
  even someone wide awake.
- Fix: ignore delta/theta for awake-state detection.
  Decide states using alpha / beta / gamma only.

## Time Windowing (Day 6)
- Day 5: one state for the WHOLE recording.
- Day 6: cut recording into small chunks (e.g. 2 sec each),
  compute a state for each chunk.
- Result: you can watch the brain state CHANGE over time.
  This is what makes real-time detection possible.

## Big Lesson of the Week
- Raw power is misleading (delta dominates, varies per person).
- Use ratios (like beta/alpha) and compare to a baseline.
- Hand-picked thresholds are fragile → this is WHY machine learning
  becomes useful later.