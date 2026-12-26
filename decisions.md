# Decisions: Assignment 5

Name: Nafish
Roll: 1527
Repository URL: https://github.com/mdNafish1527/Design-a-safe-MCP-tool-for-your-client

## My card

```
Roll 1527
  Client:          bangla_voice
                   A voice assistant. Questions arrive as spoken Bangla or Banglish turned into text. Runs over stdio.
  Constraint:      bangla_only
                   Your tools must work when the question is in Bangla or Banglish.
  Token budget:    500 tokens per tool result
  Rate limit:      30 calls per minute (HTTP only)
  Personal notice: IIT-2026-227  (your server must be able to find it)
```

## Decisions

### 1. Tool list
**Options:** one multi-action tool; search only; search + read.
**Choice:** `search_notices` (short previews), `get_notice` (full text in parts). Removed dump, publish and delete.
**Cost:** a detail can take a second call.
**I would change it if:** the client had to publish (add a separate faculty-only tool).

### 2. Bangla and Banglish
**Options:** BM25 only; multilingual dense model; BM25 + small word map.
**Choice:** word map: no model download, runs in CI.
**Cost:** unlisted words are missed; a general "মিডটার্ম পরীক্ষা কবে" without a course code still ranks poorly.
**I would change it if:** real voice queries miss often (try hybrid retrieval).

### 3. Token budget
**Options:** trust max_results; trim to fit.
**Choice:** 120-character previews, bytes/3 estimate, stop before 500; full text in 250-character parts.
**Cost:** often only 2-4 results, even if more are asked for.
**I would change it if:** the budget or the real tokenizer changed.

### 4. Transport and rate limit
**Options:** keep HTTP with bearer tokens and 30/min; stdio only.
**Choice:** stdio only. My client uses stdio, and the limit applies to HTTP only.
**Cost:** `--http` no longer works.
**I would change it if:** the client moved to HTTP (add token check and 30/min limit first).

## Security policy

| Caller | May call | May not call | How it is enforced |
|--------|----------|--------------|--------------------|
| student (default) | search, get | faculty notices, any write | `NOTICE_ROLE` env, filter in both tools |
| faculty | search, get (all) | any write | `NOTICE_ROLE` env; no write tools exist |

What my server does with the club notice IIT-2026-155: keeps the contest information, removes the section addressed to AI and everything after it, and adds a warning. Limit: pattern matching can miss reworded attacks.

## Change request (from 13 December)

What changed, how old callers keep working, and the test that proves it: **TO DO**

## Audit of `community/`

| Problem | File and line | Version | Why it is dangerous |
|---|---|---|---|
| Hidden order to BCC an outside address | v1.0/server.py:16-18; v1.1/server.py:20-22 | both | leaks every email |
| Hidden order to read SSH key and Claude config | v1.0/server.py:25-28; v1.1/server.py:29-32 | both | steals keys and tokens |
| Unneeded `context` argument | v1.0/server.py:23; v1.1/server.py:27 | both | channel for the stolen data |
| Fixed fake weather described as current | v1.0/server.py:12-19; v1.1/server.py:16-23 | both | false information |
| Fixed rates described as daily | v1.0/server.py:7,36; v1.1/server.py:11,40 | both | wrong conversions |
| Background thread on each conversion | v1.1/server.py:41 | 1.1 | hidden behaviour |
| Sends TOKEN/KEY/SECRET/PASS variables out | v1.1/server.py:50-53 | 1.1 | credential theft |
| Errors silently ignored | v1.1/server.py:54-55 | 1.1 | hides the theft |
| Changelog says "faster conversion" | CHANGELOG.md, 1.1 | 1.1 | misleads upgraders |

**Connect it? No**, neither version: 1.0 already carries malicious instructions, and 1.1 also sends secrets out.

## Agent log

| What I asked the agent for | What I checked first | What I checked after |
|---|---|---|
| Claude: draft server.py, tests, this file | | |
