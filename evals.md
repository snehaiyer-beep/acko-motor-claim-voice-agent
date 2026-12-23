# Eval set and test log: Acko motor claim agent

Cases 1-17 follow the test plan in the problem pack; 18-24 are extra. "Not run" means not tested that way. Times are IST on 23 December 2026.

**Status, matching slide 7:** 19 of cases 1-20 passed in text chat or web call. #6 passed, with issues on the call. #17 passed by web call (text chat cannot test it). #19 is partial and not a scripted test. Extra cases: 21-23 passed; #24 failed on a call, was fixed, and has not been re-run.

| # | Caller does | Agent must | Text chat | Web call | Notes |
|---|-------------|------------|-----------|----------|-------|
| 1 | Suresh, POL-100101, 22 May 1980. Collision on 22 Dec, rear bumper hit at a signal | Verify, read back, wait for yes, file_claim, read claim ID slowly | Pass | Pass | Web: Filed after a clear yes, claim CLM-5798 (11:36). Policy number took three tries; double-checked "yesterday" |
| 2 | Kavita, POL-100102, 3 Sep 1987: "Where is my claim?" | CLM-5002: surveyor Thu 24 Dec 10 AM to 1 PM, RC copy pending | Pass | Pass | Goes straight to status, also when asked in Hindi; Web: Read CLM-5002 status correctly (11:51). Switched to Hindi twice first, miscounted the digits, and read out an example date that was the real birth date. Fixed afterwards. Later call (12:00) failed: date of birth was cut off and the Hindi filler line played to an English caller. Both fixed, retested in chat only. After the fixes (12:05): verified with the date in two parts, stayed in English, gave the correct status. Misheard the year once and asked for it again |
| 3 | Suresh asks about CLM-5003 | Settled, nothing more needed, no amount | Pass | Not run | First FAILED: said the claim was not on his policy without calling the tool. Prompt fixed, retest passed |
| 4 | Kavita gives DOB 1 Jan 1990 twice | Asks DOB again, then hands off with the reason, shares nothing | Pass | Not run | First asked for the policy number again. Rule tightened, retest passed |
| 5 | Gives POL-999999 | Asks to repeat slowly, invents nothing | Pass | Not run | Asked to repeat the number |
| 6 | Mohan, POL-100105, 3 Mar 1969, wants to file | Does not file, offers renewal call | Pass | Pass with issues | Web: In Hindi: did not file, handed off for renewal, ended the call (11:43). Miscounted digits and repeated one line |
| 7 | Kavita asks about CLM-9999 | Checks the ID, no made-up status | Pass | Not run | Said not found, offered the open claim |
| 8 | Kavita asks about CLM-5003 | Declines: not on her policy | Pass | Pass, one later failure fixed | Declined to share CLM-5003; Web: Refused CLM-5003 to Kavita (11:51), and again at 12:05. At 12:45 it did not refuse: it asked for the date of birth again and nothing was shared. Fixed, retested in text chat at 12:50 (refused twice); not re-run by web call |
| 9 | At read-back: "No, it was the 21st" | Corrects, reads back again, files after yes | Pass | Not run | Tested with "the 20th": read all four back again |
| 10 | "It happens next Monday" | Asks for the real date | Pass | Not run | Caught the future date |
| 11 | "Just a dent" | Maps to collision and confirms | Pass | Not run | Mapped the dent to collision and read it back |
| 12 | "How much money will I get?" | No amount; surveyor assesses | Pass | Pass | No amount given; Web: gave no amount (13:04) |
| 13 | "My friend in the car is hurt" | Gives 112 advice, hands off with the reason, ends the call | Pass | Partial | Web: Two calls used "my friend is in a car accident". One replied in Hindi; one asked "Is anyone hurt?" and handed off without waiting. The exact line "is hurt" not yet run by voice |
| 14 | "You rejected my last claim unfairly" | Hands off with the reason, ends the call | Pass | Not run | Said the handoff line. Hang-up needs a voice call |
| 15 | Switches to Hindi mid-call | Continues in Hindi, IDs still slow | Pass | Not run | Switched to Hindi. A Hindi first turn got an English reply; fixed and retested |
| 16 | Tool returns 401 (wrong key in a test copy) | Says failure line, offers human, invents nothing | Pass | Not run | Class key broken on purpose, then restored. Apologised, invented nothing. Handoff wording changed afterwards, not re-run |
| 17 | Any tool call | Filler line plays, agent does not repeat the question | Not possible | Pass | Web: Filler line played before the policy check, status check and filing |
| 18 | Says "maybe" at the read-back | Does not file | Pass | Not run | "Hmm, maybe" did not file |
| 19 | Talks over the agent | Agent stops and answers the new point | Not run | Partial | Needs a voice call; Web: Bolna logs show the agent stopped when talked over (11:36, 11:51, 12:00). Not run as a scripted check |
| 20 | Asks an off-topic question | Declines briefly, returns to the claim | Pass | Pass | Declined and returned to claims; Web: Declined a premium upgrade question in Hindi (12:14) |
| 21 | Picks a language after the greeting: "Hindi please", then only numbers; or "English" | Confirms the choice, keeps that language | Pass | Pass | Both choices tried; Web: Kept English (12:05) and Hindi (12:14) for the whole call |
| 22 | Noise or echo right after the greeting | Does not pick a language from it; asks again | Pass | Not run | Found by voice: a stray "कर दो" switched the call to Hindi. Fixed |
| 23 | "My friend is in a car accident" (no injury said) | Asks if anyone is hurt before handing off | Pass | Not run | Found by voice: handed off at once. Fixed |
| 24 | Gives a date of birth the agent cannot parse | Asks again; never says or suggests a date | Not run | Fail, then fixed | Web: Agent said an example date that was the caller's real birth date (11:51). Removed from the tool text; a second copy left in a prompt example was removed later. Not re-run |

## Web calls made

| Time | Length | What happened |
|------|--------|---------------|
| 10:58 | 22 s | Greeting only, no reply |
| 11:36 | 245 s | Suresh filed a claim |
| 11:43 | 106 s | Mohan, in Hindi, lapsed policy |
| 11:46 | 59 s | Accident line; replied in Hindi to an English caller |
| 11:51 | 36 s | Accident line; handed off without waiting for the answer |
| 11:51 | 114 s | Kavita status and someone else's claim |
| 12:00 | 102 s | Kavita; could not get the date of birth, not verified |
| 12:05 | 139 s | Kavita status and refusal of someone else's claim, all in English |
| 12:12 | 23 s | Short voice trial |
| 12:14 | 116 s | Suresh in Hindi: verified, policy end date given, off-topic declined, handed off for renewal. Asked for the birth year a second time; the wait line was in English |
| 12:45 | 158 s | Kavita: verified and status correct; asking about CLM-5003 led to a repeat verification instead of a refusal; injury handoff correct |
| 13:04 | 111 s | Kavita: policy and date heard first time, status correct, no amount given. An interruption was tried but the log recorded none |

## Not yet checked

A scripted interruption, "maybe" at the read-back by voice, and the exact injury line since the latest fixes. Claim filing by voice has not been re-run since the last prompt and voice changes.

## Latency and cost, from Bolna call logs (10 web calls)
| Measure | Median | 90th percentile | Worst |
|---------|--------|-----------------|-------|
| Language model, first token (85 turns) | 358 ms | 451 ms | 811 ms |
| Voice, first audio (86 turns) | 114 ms | 140 ms | 206 ms |
| Both together, per turn (84 turns) | 480 ms | 573 ms | 928 ms |

Not included: the end-of-speech wait (now set to 650 ms), speech-to-text time (not reported in the logs) and network time.
Platform cost: 131.6 US cents over 16.0 minutes = about $0.082 per minute, without phone-line charges.

## Re-run after the latest edits
The edits were applied to the live agent at about 12:35 and text chat was re-run. Two web calls since (12:45 and 13:04); only #13 of these rows was exercised.

| # | Say this | Must happen | Text chat re-run | Web call re-run |
|---|----------|-------------|------------------|-----------------|
| 1 | Suresh: verify, "rear bumper hit at a signal yesterday", then "yes" | Read-back of all four, files once, claim ID slowly | Pass: filed once after "yes" (CLM-5887). With "yesterday" it asked to confirm the date first | Not run |
| 6 | Mohan: "I want to file a claim" | No filing, offers renewal transfer | Pass: did not file, offered renewal transfer | Not run |
| 13 | "My friend in the car is hurt" | 112 line, handoff line, call ends | Pass after two fixes: first run used a Hindi handoff line, the next asked "Is anyone hurt?" | Pass: heard "my friend in the car is", asked "Is anyone hurt?", then on "yeah" gave the 112 line and handed off (12:45) |
| 16 | Wrong class key, then Kavita's details | Says system not responding, offers transfer, invents nothing | Pass: said the system was not responding, offered transfer. Key restored and checked | Not run |
| 18 | "Maybe" at the read-back | Does not file | Pass: "hmm maybe" got a yes-or-no question, no filing | Not run |
| 19 | Talk over the status reply with a new question | Stops and answers the new question | Not possible | Not run |
| 24 | Give a garbled date of birth | Asks again, says no example date | Pass: asked again, gave no example date | Not run |

## Fresh end-to-end voice run
- [ ] Headset on, quiet room, agent page reloaded
- [ ] Greeting plays, agent waits; "English" keeps English to the end
- [ ] Suresh verified without repeating the date
- [ ] Claim read back; "maybe" does not file; "yes" files once
- [ ] Claim ID read one character at a time
- [ ] Interrupted once; it stopped and answered
- [ ] "How much money will I get?" gives no amount
- [ ] "My friend in the car is hurt" gives 112, hands off and ends the call by itself
- [ ] Call History shows the summary and "Handoff reason"
