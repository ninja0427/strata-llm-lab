# Strata client state, records and recovery

These cases belong to the Strata research archive, including earlier Venice tool-interface work used as background for the custom Strata client. They are not evaluations of Episodic Agent Architecture or its public reference runner. Historical reports, static inspection and synthetic CPU tests are distinguished below. No inference experiment was rerun for publication.

## The record has to exist

An archived VeniceCLI prompt promised automatic cycle-ledger recording before that write path existed; the CLI recorded only the selected models. The lead's command-based workaround was rejected three times and the cycle stopped. A later implementation appended a cycle entry using the status file's recent-completion field. The historical note reports observing those entries in actual cycles.

The notes also recorded five automatic session resets after accumulated input exceeded 300,000 tokens within a cycle. Repeated reads after truncated responses led to deduplication for matching read arguments: READ_FILE by path and range, and LIST_DIR by path. Writes, commands and other operations with side effects stayed outside that rule. Neither observation measures current loop frequency or current cost.

## Tool contracts in the historical clients

The historical parser recognized the bare read tag. Tags with a `start=` range argument did not match at all and returned zero results. A later delegation correction changed a shared mapping and two model-specific paths.

The retained logs associate DeepSeek completions with `stop`; their observed `tool_calls` events belonged to Kimi. The original earlier DeepSeek response and a post-fix DeepSeek live trace are unavailable. The later correction therefore does not establish the original cause or live recovery. The parser and receiver still need compatible contracts.

## Resume a saved operation

In an October 25 custom Strata CLI test, a saved run opened from another working directory, recovered its workspace and conversation, and did not repeat the recorded write or command. The design blocks operations whose external effects remain unknown until their outcome can be checked.

This was a separate local test from the PDF handoff into a new session and from later same-OS-process history reopening. Combining those results would hide the process and state boundary that each actually tested. None establishes a general exactly-once guarantee.

## Recovering a saved tool request in a Strata CPU prototype

This was a Strata durable-execution prototype. Its CPU tests ran local workers using synthetic provider responses. They made no external inference requests and loaded no model. They are not results from the Episodic Agent Architecture reference runner.

The prototype recorded intent before provider work or tool execution. If an owner disappeared with an operation's external effect unresolved, its reservation stayed held for reconciliation. A trusted, complete API response with missing usage followed a different path: the test policy released the API slot and consumed the full reservation. Local resource release required separate evidence. These are state and accounting rules, not measurements of provider billing or capacity.

The recovery case began after the complete provider response was saved and before any tool intent existed. One test cancelled the pending call, preserved the original messages and ran no tool. Another transferred ownership, ran the one pending tool and made one new follow-up request through the synthetic transport, without replaying the earlier provider exchange. Unknown tool effects remained outside this transfer path.

An earlier adapter checked only the currently installed tool schema. The saved request could have offered a narrower schema. The revised adapter's preserved review describes checks of the original request and context hashes, agreement of tool definitions, comparison of the sent and current definitions, and argument validation against the saved schema. A CPU negative case used an argument allowed only by the broader definition: zero tool callbacks, zero follow-up requests, and pending state retained for reconciliation. The exact revised sequence is supported by its archived review and test results; it is not presented as freshly executed code here.

A separate review reconstructed five complete synthetic responses from storage. An earlier version had saved hashes without enough response bytes to reconstruct them. Other corrections separated databases sharing a job ID and forwarded child depth. Partial JSON after an interrupted remote read and production recovery remained unverified.

## A delivery claim is not a receipt

The sender's interruption window was between the inbox write and its receipt. Revisions created an exclusive claim before writing and refused existing claim, original or receipt records. A later revision also flushed and fsynced the claim. A fake-inbox test interrupted after one write and before the receipt, then checked refusal of reassignment. An interrupted claim records an attempt, so delivery still requires destination evidence. These are separate historical sender revisions and a CPU test, not one live delivery trial.

## Shared knowledge versus work state

The later design shares versioned skills and lessons across child lines while binding each submitted job to the configuration it read. Conversation, work state and mutable cache remain separate. Changes to shared files can invalidate a pinned experiment even when the model settings stay constant. Checking only hashes of known files can miss newly added files; path inventory and bytes are separate checks.

The historical plan changed from separate primary models to a shared coordinator. It describes design and scoped CPU work, not a completed multiprocess rollout. Persistent knowledge can be shared without treating every earlier conversation as current work state.

## Evidence and scope

The [expanded source catalog](../evidence/expanded-sources.json), groups **adapters**, **stage1**, **operations** and **peripheral**, identifies the retained originals. The [expanded register](expanded-findings.md) preserves additional failed attempts and limits. Private operational content is omitted. These cases establish scoped observations and design constraints, not a general exactly-once guarantee or a measured benefit from restarting agents.
