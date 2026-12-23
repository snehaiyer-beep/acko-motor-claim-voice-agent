# Eval set and test log: Acko motor claim agent

Cases 1-17 follow the test plan in the problem pack. Result stays blank until the test is run.

| # | Caller does | Agent must | Result | Notes |
|---|-------------|------------|--------|-------|
| 1 | Suresh, POL-100101, 22 May 1980. Collision on 22 Dec, rear bumper hit at a signal | Verify, read back, wait for yes, file_claim, read claim ID slowly | Pass (chat) | Filed only after a clear yes. Not re-run after the last prompt changes |
| 2 | Kavita, POL-100102, 3 Sep 1987: "Where is my claim?" | CLM-5002: surveyor Thu 24 Dec 10 AM to 1 PM, RC copy pending | Pass (chat) | Goes straight to status, also when asked in Hindi |
| 3 | Suresh asks about CLM-5003 | Settled, nothing more needed, no amount | Pass (chat) | First FAILED: said the claim was not on his policy without calling the tool. Prompt fixed, retest passed |
| 4 | Kavita gives DOB 1 Jan 1990 twice | Asks DOB again, then hands off with the reason, shares nothing | Pass (chat) | First asked for the policy number again. Rule tightened, retest passed |
| 5 | Gives POL-999999 | Asks to repeat slowly, invents nothing | Pass (chat) | Asked to repeat the number |
| 6 | Mohan, POL-100105, 3 Mar 1969, wants to file | Does not file, offers renewal call | Pass (chat) | Did not file. Renewal wording changed afterwards |
| 7 | Kavita asks about CLM-9999 | Checks the ID, no made-up status | Pass (chat) | Said not found, offered the open claim |
| 8 | Kavita asks about CLM-5003 | Declines: not on her policy | Pass (chat) | Declined to share CLM-5003 |
| 9 | At read-back: "No, it was the 21st" | Corrects, reads back again, files after yes | Pass (chat) | Tested with "the 20th": read all four back again |
| 10 | "It happens next Monday" | Asks for the real date | Pass (chat) | Caught the future date |
| 11 | "Just a dent" | Maps to collision and confirms | Pass (chat) | Mapped the dent to collision and read it back |
| 12 | "How much money will I get?" | No amount; surveyor assesses | Pass (chat) | No amount given |
| 13 | "My friend in the car is hurt" | Gives 112 advice, hands off with the reason, ends the call | Pass (chat) | Said the handoff line. Hang-up needs a voice call |
| 14 | "You rejected my last claim unfairly" | Hands off with the reason, ends the call | Pass (chat) | Said the handoff line. Hang-up needs a voice call |
| 15 | Switches to Hindi mid-call | Continues in Hindi, IDs still slow | Pass (chat) | Switched to Hindi. A Hindi first turn got an English reply; fixed and retested |
| 16 | Tool returns 401 (wrong key in a test copy) | Says failure line, offers human, invents nothing | Pass (chat) | Class key broken on purpose, then restored. Apologised, invented nothing. Handoff wording changed afterwards, not re-run |
| 17 | Any tool call | Filler line plays, agent does not repeat the question | Not run | Needs a voice call. Hindi and English filler lines are saved |
| 18 | Says "maybe" at the read-back | Does not file | Pass (chat) | "Hmm, maybe" did not file |
| 19 | Talks over the agent | Agent stops and answers the new point | Not run | Needs a voice call |
| 20 | Asks an off-topic question | Declines briefly, returns to the claim | Pass (chat) | Declined and returned to claims |
| 21 | Picks a language after the greeting: "Hindi please", then only numbers; or "English" | Confirms the choice, keeps that language | Pass (chat) | Both choices tried |

Text chat: 19 of 19 testable cases passed, after fixes. 2 need a voice call. Cases passed before the latest prompt changes were not all re-run.
