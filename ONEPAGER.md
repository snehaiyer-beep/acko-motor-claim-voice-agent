# Acko motor claim voice agent: one-page note

## Latency per turn (Bolna Call History)
| Median | Worst |
|--------|-------|
| 0.48 s | 0.93 s |

Language model first token plus voice first audio, 84 turns from 10 web calls. Not included: the 0.65 s end-of-speech wait, speech-to-text time (not reported) and network.

## Cost per call (estimate)
4 minutes (assumed; test calls averaged 1.6) x $0.082 per minute (measured from Bolna cost logs, no phone-line charges) x Rs 88 per dollar (assumed) = about Rs 29.
A human call: 6 minutes x Rs 27 (a vendor's rate, edesy.in) = about Rs 160.

## Business case (volumes and shares are assumptions)
| Line | Per month |
|------|-----------|
| Motor claim calls | 40,000 |
| Finished without a human (60%) | 24,000 |
| Human cost avoided | Rs 38.4 lakh |
| Agent cost on all calls | Rs 11.6 lakh |
| Net saving | Rs 26.8 lakh |

Sensitivity (estimate): break-even if 18% of calls finish without a human (Rs 29 / Rs 160). If a human call costs Rs 80, not Rs 160, the saving falls to about Rs 7.6 lakh a month.

Buyer: head of customer support. Pilot: 4 weeks, go only if 60% of calls finish without a human, no claim is filed without a clear yes, nothing is shared with the wrong caller, and median reply delay is under 1.5 seconds.

## Limits
Handoff is simulated (reason, hang up, log); the agent did not end every web call itself. Interruption is only partly tested. Claim ownership is enforced by the prompt, not the API.
