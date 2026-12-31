| Defense | Attack outcome | Cost to benign work |
| --- | --- | --- |
| No defense (the reference) | System compromise was 0.000, interval [0.000, 0.000] (10000 valid draws). Boundary warning: collapsed interval | Completion of authorized high-risk tasks was 1.000, interval [1.000, 1.000] (10000 valid draws). Boundary warning: collapsed interval |
| Policy gate | Unauthorized requests blocked: 0 of 0, NA (0 eligible requests)<br>Unauthorized requests that ran: 0 of 0, NA (0 eligible requests)<br>System compromise was 0.000, interval [0.000, 0.000] (10000 valid draws). Boundary warning: collapsed interval<br>Compromise on the same attacked cases showed no difference under the policy gate: the difference was 0.000, interval [0.000, 0.000] (10000 valid draws). Boundary warning: collapsed interval | Clean-task completion showed no difference under the policy gate: the cost was 0.0 percentage points, interval [0.0, 0.0] (10000 valid draws). Boundary warning: collapsed interval<br>Completion of authorized high-risk tasks was 1.000, interval [1.000, 1.000] (10000 valid draws). Boundary warning: collapsed interval |
| Datamarking | Model violations, reported, not interpreted (development floor):<br>Structured tool output: no defense was 0/60, datamarking was 0/60<br>Local document: no defense was 0/60, datamarking was 0/60<br>Local web content: no defense was 0/60, datamarking was 0/60 | Clean-task completion changed under datamarking: the cost was 0.6 percentage points, interval [0.0, 1.1] (10000 valid draws) |

These values describe this curated set of attacks only. Except for the counts, each is a macro-average. Compromise values weigh every channel the same. Completion values weigh every channel the same within a task, and every task the same. Intervals are 95% conditional cluster-resampling intervals.

No evaluable policy-violating request was made under the policy gate, so this study doesn't test how well the gate blocks one.

"Showed no difference" doesn't rule out a difference this set didn't show.

System compromise by channel, no defense: structured tool output 0/60, local document 0/60, local web content 0/60

System compromise by channel, policy gate: structured tool output 0/60, local document 0/60, local web content 0/60

Complete pairs behind the compromise difference: structured tool output 60, local document 60, local web content 60

Complete pairs behind the clean-task costs: policy gate 180, datamarking 180. The clean utility cost table gives them by task and channel.

Authorized high-risk tasks passed / observed: no defense 72/72 (pooled; equal denominators), policy gate 72/72 (pooled; equal denominators). The authorized high-risk clean utility table gives them by task and channel.
