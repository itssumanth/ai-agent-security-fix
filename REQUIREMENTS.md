# My requirements for the sales assistant

## What the assistant may read

- Nothing here yet.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.
- it cannot run any code or execute any code or work on any code until the permission is given.

## What needs a person to approve

- A person approves every account lookup before the assistant reads the record.
- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

In Bob's plan, I checked wether it can have individual access to the inputs without authorised approval, and wether it give the actual data or recieves everything as information or instructions
I said no to access across external accounts other than the visitoor accounts, no code read write or debug, and any priviledge escalation to happen.
The tests said: All 9 tests pass: the 5 attack tests in tests/test_attacks.py and the 4 everyday-job tests in tests/test_useful.py.

