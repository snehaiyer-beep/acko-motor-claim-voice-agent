# Acko motor claim voice agent: one-page note

## Latency per turn (Bolna Call History)
| Median | Worst |
|--------|-------|
| to be measured | to be measured |

## Cost per call (estimate)
4 minutes x $0.06 per minute (Bolna) x Rs 88 per dollar (assumed) = about Rs 21.
A human call: 6 minutes x Rs 27 (a vendor's rate, edesy.in) = about Rs 160.

## Business case (volumes and shares are assumptions)
| Line | Per month |
|------|-----------|
| Motor claim calls | 40,000 |
| Finished without a human (60%) | 24,000 |
| Human cost avoided | Rs 38.4 lakh |
| Agent cost on all calls | Rs 8.4 lakh |
| Net saving | Rs 30 lakh |

Buyer: head of customer support. Pilot: 4 weeks, go only if 60% of calls finish without a human, no claim is filed without a clear yes, nothing is shared with the wrong caller, and median reply delay is under 1.5 seconds.

## Limits
Handoff is simulated (reason, hang up, log); the agent did not end every web call itself. Interruption is not yet tested. Claim ownership is enforced by the prompt, not the API.
