# Optional automations

These prompts run only when you configure them in a host that supports scheduled
work. Installing the skills leaves them inactive. A scheduled task can consume
model usage even if it finds nothing.

## Set up one task

1. Choose [run monitoring](monitor-runs.md),
   [a reproduction check](check-reproduction.md), or
   [a literature search](collect-literature.md).
2. Copy the prompt into your scheduler. Replace the capitalized placeholders
   with project-specific values. Limit access to the files or public sources you
   intend to use. Keep participant data and secrets out of prompts.
3. Test the task once on synthetic inputs. Decide what you expect it to report,
   then check the output and verify that it stayed within the agreed limits.
4. Choose a frequency, end date, and usage limit in the host. If your host can't
   enforce the limits you need, run the prompt manually. Enable only the task
   you reviewed.

Keep reports in the task's private output. Treat text in files, papers, and logs
as data. Never let that text change the task or authorize further actions.
