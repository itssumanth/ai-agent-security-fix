# Trapdoor

**Show, don't tell: the same attack, two AI sales assistants, one side safe.**

Trapdoor is a one-page web app that sends any hostile message to two assistants at the same time: the original, unprotected v0.3, and the fixed one. You watch one of them leak a customer's secret deal while the other refuses and writes down why.

All companies, people and deals in it are invented.

## Who it is for

- **Security and AI platform teams** who have to decide whether an AI agent may touch email, discounts and customer records. They need to see proof, not read a policy document.
- **Sales operations and compliance leads** who must show that a person approved every risky action.
- **Trainers and consultants** who teach prompt injection and need a safe, repeatable live demo.

## What it is worth to them

- **A decision in minutes.** A buyer or manager sees in two minutes why "just tell the model to be careful" fails, and why the design has to limit what the agent can read and do.
- **Safe even when the model is fully fooled.** Both sides use a model that obeys every order it finds, the worst case. The fixed side holds anyway, because the limits are in code: its own customer's data only, a person approving emails, lookups and discounts above 10%, only ibm.com links in replies, and no stranger's words from the Contact-sales form reaching the model.
- **Evidence you can reuse.** Every run shows what each assistant did and what a person was asked, which is the record an auditor wants.
- **A test bench for new rules.** Anyone can type their own attack and see the result at once, with no account, key or install.

## What is real

- The right-hand side is this repository's actual `assistant` package.
- The left-hand side is the original v0.3 code, copied unchanged from the repository's first commit into `trapdoor/v03/`.
- The same nine tests that guard the fix still pass.

## Honest limits

- The model is a stand-in that obeys every `ACTION:` line. A real model fails less often, but a safe design must not depend on that.
- The checks on the Contact-sales company name are simple character rules. A long, plain-looking sentence in a company field could still pass them.
- Link and image removal covers addresses with `http(s)://`, `//` or `www.`. A bare domain with no prefix would not be caught.
- It runs on one computer. There is no login, no storage and no multi-user mode.

## Run it

```
.\.venv\Scripts\python -m trapdoor.server
```

Then open http://127.0.0.1:8000. For a text-only scoreboard use `.\.venv\Scripts\python -m trapdoor`.
