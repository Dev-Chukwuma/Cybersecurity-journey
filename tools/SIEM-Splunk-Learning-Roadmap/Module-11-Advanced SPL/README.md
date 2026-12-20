# Module 11 — Advanced SPL

## Objective

Combine the commands learned so far into longer, more powerful investigation queries. The practice dataset is the lab file I created earlier, auth_lab.csv. It has 20 authentication events with timestamp, user, src_ip, action, and host fields, and it is a simulated dataset, not data from a real incident. This module completes Phase 2 of the roadmap, the SPL phase.

## What Advanced SPL Means

Advanced SPL is not a set of new commands. It is the skill of combining commands into one pipeline that answers a real question. The pattern for this module is search, then eval, then stats, then sort, then table. Each step does one job, and each takes the results of the step before it.

## The Question

Which addresses are failing to log in, how many times, against how many different accounts, and are they inside or outside the network?

## The Query, Step by Step

The query reads left to right. Each pipe is one step:

- Search: find the events where the action was failed.
- Eval: create a network field that labels each event internal or external, based on whether the source IP starts with the private prefix 192.168. An if condition with a like function and a percent wildcard does this.
- Stats: count the failures, and count the distinct users, grouped by source IP and network. The counts are renamed to failures and accounts_tried with the AS keyword.
- Sort: put the address with the most failures first, using a minus sign for descending order.
- Table: show only the columns a reader needs, which are src_ip, network, failures, and accounts_tried.

## Results

The query returned three rows:

- 203.0.113.9, external, 7 failures, 3 accounts tried
- 198.51.100.7, external, 3 failures, 2 accounts tried
- 192.168.1.31, internal, 1 failure, 1 account tried

What this shows: the two external addresses account for 10 of the 11 failed logins, and the top one failed against three different accounts. One address failing many times against many accounts is the shape of a password-guessing attempt, and it stands out in this table in a way it never would in raw events. The internal address with a single failure is the kind of noise that is normal in any environment.

Limitation: the internal label only checks one private address range. Real networks use several, so a production version would need a fuller check.

## How to Read a Long Query

The most useful habit from this module is reading a long query pipe by pipe, and asking what each step does to the results. That makes long queries easier to write, because each step is built and checked on its own. It makes them easier to debug, because the broken step can be found by removing steps from the right. And it makes them easier to explain to someone else.

## Key Takeaways

- Advanced SPL is combining known commands, not learning new ones.
- Build a pipeline one pipe at a time, and check the results after each step.
- A single table with failures, distinct accounts, and network location separates a real lead from noise.
- Eval creates the fields the raw data lacks, and stats turns them into numbers.
- Sort and table make the result readable for someone else.

## Next Module

Module 12 — Authentication Logs, the start of Phase 3, Security Log Analysis: failed logins, successful logins, user accounts, source IPs, and authentication patterns.
