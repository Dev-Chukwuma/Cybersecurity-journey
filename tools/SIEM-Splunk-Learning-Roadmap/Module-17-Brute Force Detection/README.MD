# Module 17 — Brute-Force Detection

## Objective

Build a first real detection in Splunk: a search that finds repeated authentication failures from one source in a short time. The practice data is the lab file I created earlier, auth_lab.csv, with 20 authentication events and timestamp, user, src_ip, action, and host fields. It is a simulated dataset, not data from a real incident. This is the first module of Phase 4, Threat Detection.

## From Investigation to Detection

Until now I investigated by hand, searching and reading results. A detection is a search that finds a pattern automatically, so it is built once and rerun. It can later become an alert, which is covered in the alerts module.

The roadmap states the logic as a sentence: multiple failed logins from the same source IP in a short time period mean a possible brute-force attack. Each part of that sentence becomes a piece of the search:

- Failed logins: a filter on the action field equal to failed.
- Short time period: the bin command with a span of one minute, from the time-based analysis module, which puts each event into a one-minute bucket.
- Same source IP: the stats command, counting events grouped by the time bucket and the source IP.
- Multiple: the where command, which keeps only rows that pass a threshold. Here, 5 or more failures.

I also counted distinct users in each bucket with the dc function, so each row shows how many different accounts were tried.

## The Detection

The search filters to failed events, bins the time by one minute, counts failures and distinct accounts by time bucket and source IP, and keeps only rows where failures are at least 5.

## Results

With a threshold of 5, the detection returned one row: source 203.0.113.9, time bucket 09:15:00, 7 failures, 3 accounts tried. This matches what I had found manually in the earlier statistics module, which is what a new detection should do: confirm known results before it is trusted on new data.

## Tuning the Threshold

A threshold is a judgment call. I reran the same search with different values:

- A threshold of 5 returned 1 row. This is the clear attack.
- A threshold of 2 returned 2 rows. The second was 198.51.100.7, with 2 failures in the 11:30 minute.
- A threshold of 1 returned 4 rows. This includes ordinary single typos, such as one failed login from an internal address.

The trade-off: a low threshold catches slower attempts but adds noise from ordinary typos. A high threshold is quiet, but can miss an attacker who goes slowly. There is no correct number in the abstract. It depends on how many false alarms an analyst team can handle, and on what normal looks like on that network.

## Limits of This Detection

These go in the write-up because a detection that hides its blind spots is a risk:

- Slow attacks: 198.51.100.7 failed three times in total across the day, but never more than twice in a single minute. A rule built on one-minute buckets would never flag it, even at a threshold of 3.
- Boundary splitting: a burst that crosses a minute boundary can be split in half. Seven failures could appear as three in one bucket and four in the next, and neither passes a threshold of 5.
- One field only: the rule only watches the source IP. An attacker rotating addresses would spread failures out and stay under the threshold.
- Failures only: the rule says nothing about what happened after. In this dataset, the flagged address had a successful admin login about 60 seconds after its first failure. That follow-up check is the subject of a later module, account compromise detection.

## Key Takeaways

- A detection is a search that finds a pattern automatically, built from pieces you already know.
- Translate the logic sentence into commands: filter, bucket, count by, threshold.
- Check a new detection against results you already trust before relying on it.
- Threshold tuning trades noise against missed attacks, and there is no universal number.
- Write down the blind spots. Slow attacks and bucket boundaries are real gaps in this design.

## Next Module

Module 18 — Suspicious Login Detection: unusual login times, multiple source IPs, repeated authentication failures, and unusual account activity.
