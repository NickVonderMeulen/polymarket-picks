# AI Usage Disclosure

This file records AI assistance used while preparing this repository for the IS 4010 final project. It should be updated by the project owner if additional tools or assistance are used.

## Tools used
- **ChatGPT (OpenAI):** Used in this development session to inspect the existing public repository structure and Python application, identify assignment gaps, propose deterministic unit-test coverage, and draft project documentation and a GitHub Actions test workflow.
- Cluade AI. Used to help decide the perameters and setup the original structure.

## Where AI helped
- Reviewed the existing `polytracker.py` design and identified pure helper functions that can be tested without calling external APIs.
- Drafted pytest cases using fixed local inputs for parsing, numeric helpers, order-book calculations, market classification, and wallet-independence logic.
- Drafted the README, agent instructions, and continuous-integration workflow to align the repository with the course rubric.

## Limitations and verification
- AI-generated code and documentation are drafts, not proof that the project works. The project owner must run the test suite locally and inspect the GitHub Actions result before submission.
- This session's repository inspection did not execute the full live application against Polymarket or sportsbook services. Network availability, API response changes, rate limits, and optional email configuration remain outside the scope of offline unit tests.
- AI may misunderstand the actual history of the project or the behavior of an external API. Any statement about personal development decisions, debugging experiences, or tools used beyond this session must be corrected by the project owner rather than presented as fact.

## What I would do differently next time
I would write a small test alongside each new piece of logic, run the tests before and after refactoring, and verify API assumptions against current provider documentation. I would also record any AI-generated suggestion that was rejected or corrected while the work is happening, so this disclosure can describe concrete examples rather than relying on memory.

## review
- I came up with this idea weeks ago and used claude and python to help me create this. We went back and fourth many times making the perameters more strick or less strict, changed the formating, and much more. It was not profitable a few weeks ago then i changed the perameters then nothing showed up it was to strict. I am still unsure of the profitability right now.
- I realized this could be used as the project so i used chat gpt to make the necessary trades.
