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

"If the job doesn't complete, ops can re-run it as long as the lock was released. If the lock wasn't released, escalate."

This assumes "may potentially" means ops is allowed to re-run it. If re-running is expected, change "can re-run it" to "should re-run it".

</td>
<td valign="top">

If the job could not be completed, ops may be able to re-run it, but only if the lock was released. Otherwise, the problem should be escalated.

</td>
</tr>
</table>
