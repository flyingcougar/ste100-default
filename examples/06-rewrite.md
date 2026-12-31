# Rewrite

## Prompt

~~~~text
Make this clearer: 'In the event that the job has not been able to be completed, it may potentially be re-run by ops, provided the lock was released, otherwise escalation should take place.'
~~~~

## Replies

<table>
<tr>
<th width="50%">Plugin off</th>
<th width="50%">Plugin on</th>
</tr>
<tr>
<td valign="top">

"If the job didn't complete, ops can re-run it as long as the lock was released. If it wasn't, escalate."

</td>
<td valign="top">

"If the job could not be completed and the lock was released, ops may re-run it. If the lock was not released, ops should escalate."

The original does not say who should escalate. I assumed ops, so change that if another team does it.

</td>
</tr>
</table>
