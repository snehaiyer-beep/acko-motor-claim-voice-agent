# Acko motor claim voice agent

Mesa School case study with a mock API and mock data. Not affiliated with or endorsed by Acko.

A policy holder calls after an accident, theft or flood. The agent verifies them, registers a new claim or reads an existing one, in English or Hindi.

Agent ID: `42c42a1e-4ff4-4208-8d7e-cce93aee85aa`

## How a call goes
1. **Greeting:** the agent asks which language the caller prefers, English or Hindi.
2. **Language:** it confirms the choice and keeps it for the call. It changes only if the caller asks or speaks a full sentence in the other language.
3. **Verify:** policy number and date of birth. Nothing is shared until this succeeds.
4. **Status:** reads status, next step and pending documents, only for a claim on the caller's own policy.
5. **New claim:** collects what happened, the date and the damage type, reads all details back, and files only after a clear yes.
6. **Handoff (simulated):** for an injury, dispute, two failed checks or a request for a person, the agent says why it is transferring the caller, ends the call, and the call is logged with a summary and a handoff reason. No person is actually connected.

## Components map

```mermaid
flowchart LR
  C[Caller] --> STT[Speech to text] --> LLM[LLM + prompt] --> TTS[Text to speech] --> C
  LLM -->|verify_policy| P[(Policies)]
  LLM -->|get_claim_status / file_claim| K[(Claims)]
  LLM -->|handoff: reason, hang up| H[(Call log for claims team)]
  subgraph API[Mesa Sandbox API]
    P
    K
  end
```

## Stack
| Part | Choice | Reason |
|------|--------|--------|
| STT | Bolna `syl`, Hindi | Same as the practice agent. On calls it sometimes writes English speech in Hindi letters; the prompt allows for that |
| LLM | Azure gpt-4.1-mini, temperature 0.1 | Fast and follows tool rules. Bolna retires it on 31 Dec 2026, so it needs migrating |
| TTS | ElevenLabs turbo v2.5 | Low-latency voice that speaks both languages |
| Telephony | Vobiz | Default on the practice agent |

## Files
| File | What it holds |
|------|---------------|
| `prompt.md` | System prompt |
| `tools.json` | The three custom functions, with a short filler line. The class key is a placeholder |
| `build_agent.py` | Creates or updates the agent, sets the greeting, hang-up rule and call summary |
| `evals.md` | Eval set and test log |
| `ONEPAGER.md` | Latency, cost per call and business case |

## Setup
1. Make a `.env` file (never commit it) with `BOLNA_API_KEY`, `MESA_CLASS_KEY` and, to update an existing agent, `AGENT_ID`.
2. Run `python build_agent.py`. It copies voice settings from a Bolna agent named "CareFirst Clinic", then applies `prompt.md` and `tools.json`.
3. The "Handoff reason" extraction was added once through the Bolna API (Extractions tab), not by the script.

## Tests
Tested in text chat and by web call. Some cases are only checked in text chat, and the latest fixes are not all re-run by voice. Details in [evals.md](evals.md).

## Latency and cost
| Measure | Value |
|---------|-------|
| Latency per turn (model + voice start), median and worst | 0.48 s and 0.93 s. Excludes the 0.65 s end-of-speech wait, speech-to-text and network |
| Measured platform cost per minute, without phone line | about $0.082 |

## Known limits
- Interruption is only partly tested: the logs show the agent stopping when talked over, with no scripted check.
- The filler line is in English even on Hindi calls.
- Handoff is simulated. The agent ended some web calls itself after the handoff line, not all.
- Claim filing was re-run in text chat, not by web call, after the latest prompt changes.
- The agent confirms relative dates such as "yesterday" before the read-back.
- Ownership of a claim is checked by the prompt, not by the API. In production the API should enforce it.
