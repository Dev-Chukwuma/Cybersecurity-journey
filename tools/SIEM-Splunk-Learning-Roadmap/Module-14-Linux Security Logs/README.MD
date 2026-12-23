# Module 14 — Linux Security Logs

## Objective

Analyze Linux authentication logs in Splunk: SSH authentication, failed login attempts, successful logins, user activity, and authentication failures. The practice data is a 12-line lab log I wrote myself, linux_auth.log, in the standard Linux syslog format. It is a simulated log, not data from a real system.

## Where Linux Records Authentication

Linux writes authentication events to a log file. On Debian and Ubuntu systems it is the auth log file, and on Red Hat and CentOS systems it is the secure log file. The messages used most in this module:

- Failed password: a wrong password. The words invalid user in the same line mean the account does not exist on the system.
- Accepted password or Accepted publickey: a successful SSH login.
- Invalid user: an attempt to use an account that does not exist.
- sudo: a user ran a command with root privileges. This is the user activity part.

## Getting the Data In

I uploaded the file through Add Data and chose the linux_secure source type, found under Operating System. This is the same source type that failed in Module 03, because that file used a different date format. This file matches the expected timestamp format, so the events were parsed correctly. A count over the file's source returned 12 events, matching the file.

## SSH Authentication, Failed Logins, and Successful Logins

The raw lines have no fields, so I extracted them with rex. The pattern captures the result (Failed or Accepted), the login method (password or publickey), the user, and the source IP. An optional group for the words invalid user is included, because failed logins for accounts that do not exist contain it. I then counted events by result and source IP.

Results: five rows. The top row was a failed result from 203.0.113.9 with a count of 5. The other four rows each had a count of 1: an accepted login from 203.0.113.9, an accepted login from 192.168.1.20, a failed login from 192.168.1.31, and an accepted login from 192.168.1.31.

Two addresses had both failures and a success, and they mean different things:

- 192.168.1.31 had one failure and then a success. That is a typo.
- 203.0.113.9 had five failures and then a success. That is the pattern of a brute-force attempt followed by a compromise.

Failure count and account variety separate the two. Count alone does not.

## A Gap in the Pattern

The log has a line that says Invalid user guest from 198.51.100.7. It contains neither the word Failed nor the word Accepted, so the first pattern skipped it. A query can look complete and still miss a whole category of events. After a pattern is built, it is worth checking what it leaves out, not only what it catches.

## User Activity

I searched the sudo events and extracted the user and the command with rex, then displayed time, user, and command as a table. Two rows came back:

- 09:16:30, admin, a command reading the system password hash file.
- 14:03:11, divine, a routine package list update.

The first command is the one to investigate first. It ran 28 seconds after the admin login from the same external address that had just failed five times. Reading password hashes right after a suspicious login is a classic post-compromise step. The second command is ordinary maintenance.

## Authentication Failures

I searched for both failed passwords and invalid user lines, extracted the user and source IP with a pattern that handles both line styles, and counted failures, distinct accounts, and the list of accounts by source IP.

Results: three rows.

- 203.0.113.9: 5 failures across 4 distinct accounts, which were admin, oracle, postgres, and root. Two of those accounts, oracle and postgres, do not exist on the system.
- 192.168.1.31: 1 failure, 1 account.
- 198.51.100.7: 1 failure, 1 account.

Trying accounts that do not exist is a strong signal. A real user rarely mistypes a username that is not on the system, while an attacker working through a list of common service accounts does it constantly.

## Key Takeaways

- Failure count plus account variety separates a typo from a brute-force attempt.
- A failure followed by a success from the same address is the pattern to chase.
- Sudo activity right after a suspicious login is where the investigation goes next.
- Invalid user attempts are a strong attacker signal.
- Check what a pattern leaves out, not only what it catches.

## Next Module

Module 15 — Web and Network Logs: HTTP requests, source IPs, status codes, user agents, suspicious requests, and network activity.
