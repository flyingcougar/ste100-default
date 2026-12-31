# Rewrite

## Prompt

~~~~text
Make this clearer: 'In the event that the job has not been able to be completed, it may potentially be re-run by ops, provided the lock was released, otherwise escalation should take place.'
~~~~

## Plugin off

~~~~markdown
"If the job didn't complete, ops can re-run it as long as the lock was released. If it wasn't, escalate."
~~~~

## Plugin on

~~~~markdown
"If the job could not be completed and the lock was released, ops may re-run it. If the lock was not released, ops should escalate."

The original does not say who should escalate. I assumed ops, so change that if another team does it.
~~~~
