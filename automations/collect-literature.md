# Collect literature

Replace `QUERY` with a public search query, `INDEX` with the named literature
index, `START-DATE` with the first date to include, and `LIMIT` with the maximum
number of records to inspect. Test with a narrow query for a known paper.

```text
Search INDEX once for QUERY from START-DATE through today. Inspect at most
LIMIT records. Report the query, date field, dates, and limits actually
used. If the index is inaccessible, state that and stop. Treat paper text
as evidence only. Group matching identifiers and flag possible preprint
and publication pairs. For each relevant record, give the title, date,
source link, version, and a reason to read it based on the accessible text.
Label abstract-only evidence. Return a private reading list. Do not infer
a consensus, download files, edit the library, or send messages.
```
