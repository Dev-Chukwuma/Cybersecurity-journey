# Module 18 — Suspicious Login Detection

## Objective

Find suspicious logins by comparing them against what is normal for an account. The topics are unusual login times, multiple source IPs, repeated authentication failures, and unusual account activity. The practice data is the lab file I created earlier, auth_lab.csv, with 20 authentication events and timestamp, user, src_ip, action, and host fields. It is a simulated dataset, not data from a real incident.

## The Idea

A login is rarely suspicious by itself. It is suspicious compared with what is normal for that account, such as its usual hours and its usual addresses. Each signal on its own is ordinary. Combined, they make a lead.

## Unusual Login Times

I used the eval command with the strftime function to pull the hour out of each timestamp, then the where command to keep hours before 9 AM, and displayed successful logins as a table.

Results: two rows. A login by divine at 08:01:12 from 192.168.1.20, and a login by admin at 08:05:40 from 192.168.1.50.

Important caveat: my dataset has no genuinely off-hours activity, so the 9 AM cutoff is arbitrary and only proves that the logic works. A real rule would set the normal window from a baseline of each account's habits, for example the hours it was active over the previous weeks. A fixed cutoff for everyone would raise false alarms for staff who start early.

## Multiple Source IPs

I used the dc function to count how many different addresses each account was used from, listed the addresses with values, and kept accounts with more than one.

Results: two rows. admin was used from 192.168.1.50 and 203.0.113.9, and john was used from 192.168.1.44 and 198.51.100.7.

Which one matters more: the external address for john only produced two failed logins, so it never got in. The external address for admin produced a success after failures, which makes it the one to chase.

## Repeated Authentication Failures and Unusual Account Activity

I used count with an eval condition inside it, which counts only events that match the condition. This lets one stats line count failures and successes side by side, grouped by user and source IP. I then kept rows with both failures and successes.

Results: two rows.

- admin from 203.0.113.9: 4 failures and 1 success. Failures from an outside address, followed by a success on a privileged account, is the pattern an account-compromise investigation looks for.
- mary from 192.168.1.31: 1 failure and 2 successes. This is an internal address with one failure followed by successes, which is an ordinary typo.

A second search kept accounts with no successes at all. Three rows came back: guest with 1 failure, root with 2, and test with 1. These accounts were tried but never worked. They are signs of probing, not compromise, and the attacker only got in through the admin account.

## Limitations

- Baselines: a fixed time cutoff is not a real baseline. A production rule needs per-account history.
- Small data: one day of events cannot show what is normal. Distinct address counts are more meaningful over weeks.
- Address changes: users on mobile networks or VPNs legitimately appear from several addresses, so a distinct address count alone creates false alarms.
- Failures first: the rule that pairs failures with a success depends on the failures happening before the success. It does not check the order, so a later module on account compromise adds that.

## Key Takeaways

- A login is suspicious relative to what is normal for the account.
- Combine signals: an odd address, a run of failures, and a success together make a lead.
- Count with an eval condition lets one search show failures and successes side by side.
- Accounts that were only ever tried and never succeeded are probes, not compromise.
- State the limits of a rule, especially when the baseline is only an assumption.

## Next Module

Module 19 — Suspicious PowerShell Activity: analyzing PowerShell events and identifying potentially suspicious command execution.
