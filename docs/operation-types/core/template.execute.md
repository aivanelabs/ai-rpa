---
{
  "schemaVersion": 1,
  "operationType": "template.execute",
  "executorClass": "aivane.core.executor.TemplateExecuteExecutor",
  "displayName": "Execute subtemplate",
  "description": "Call and execute subtemplates, support parameter passing and OUTPUT collection, and configure timeout and failure handling strategies",
  "category": "process_control",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "templateId",
      "type": "string",
      "required": true,
      "description": "Target subtemplate ID."
    },
    {
      "name": "parameters",
      "type": "object",
      "required": false,
      "description": "Input parameters passed to the child template."
    },
    {
      "name": "checkpointPath",
      "type": "string",
      "description": "Enable local stage recovery. Choose a separate absolute .checkpoint file per item and stage in an existing persistent folder. Requires checkpointKey."
    },
    {
      "name": "checkpointKey",
      "type": "string",
      "description": "Stable identity including application, stage revision, destination, item and input revision. Required with checkpointPath. A different key stops the run."
    },
    {
      "name": "checkpointVerifier",
      "type": "string",
      "description": "Optional fixed ID of a read-only template for pending and completed stages. Use compatible inputs and identical outputs, then set checkpointVerified to true only after readback."
    },
    {
      "name": "retryReadOnlySetup",
      "type": "boolean",
      "description": "Opt in for a new stage only. Allow a later run to repeat the initial page setup if the runtime confirms that no change could have started. Use only repeatable read-only page URLs. Never change this setting on existing progress.",
      "ui": {"section":"advanced"}
    },
    {
      "name": "outputPrefix",
      "type": "string",
      "required": false,
      "description": "The prefix used when recycling subtemplate output variables."
    },
    {
      "name": "timeout",
      "type": "integer",
      "allowedTypes": [
        "integer",
        "string"
      ],
      "required": false,
      "description": "Execution timeout, in milliseconds."
    },
    {
      "name": "continueOnFailure",
      "type": "boolean",
      "required": false,
      "defaultValue": false,
      "description": "Whether to continue the current template when the subtemplate fails to execute."
    }
  ],
  "display": {
    "summary": {
      "template": "Call template {templateId}{continueOnFailure}",
      "tokens": {
        "templateId": {
          "param": "templateId",
          "kind": "template"
        },
        "continueOnFailure": {
          "when": {
            "param": "continueOnFailure",
            "equals": true
          },
          "text": ", continue on failure"
        }
      }
    }
  }
}
---

# template.execute

Use a checkpoint for one business change with independently verified results.
Pass checkpointPath, checkpointKey and optionally checkpointVerifier alongside templateId.
Keep a trusted local file per stage in an existing folder. Protect and retain it with the batch.
Before a new write, check actual ownership and the absence of an earlier result even when the file is missing.
By default the runtime saves an intent first. The child must itself perform readback before reporting success.
Only a successful child can commit the declared outputs. Return stable non-secret JSON values,
preferably a result ID. Never return a browser handle or credentials. Keep the record below 1 MiB.
Only declared outputs are restored. Reopen pages and rebuild transient variables explicitly.
Keep continueOnFailure false. A failed or interrupted stage stays pending.

When re-entering a pending stage without a verifier, execution stops. For a completed
stage without a verifier the saved outputs are restored without executing the child.
With a verifier, both cases run the verifier instead of the original child. Give it
the same input names and types it needs, and exactly the same declared outputs.
The verifier receives checkpointState (pending or verified) and checkpointOutputs
(empty for pending). Read actual state, require a unique match, return the stable
outputs and finally set checkpointVerified to boolean true with variable.assign.
An unconfirmed result, changed output, damaged file or identity mismatch stops the stage.
Do not reset the file to force a retry.

Verifier steps support ordinary variable and data operations, assertions, control flow,
nested calls without checkpoint options, read-only file operations (file.checkpoint
must use literal action read), page opening, navigation to read-only pages and
web observations. Use trusted read-only destinations. Clicks, input, uploads,
arbitrary browser scripts, file writes and downloads are disallowed in verifiers.

## Retrying page setup

For a new stage, set the fixed boolean retryReadOnlySetup to true only if opening its
initial page again is harmless. Use a trusted read-only address and bind checkpointKey
to the exact destination, item and input revision. A setup receipt allows a later call
to start the child again. Opening a page, reading page or element details, extracting
records, waiting and assertions can be setup steps. A guard, nested call, script,
navigation, assignment, click, upload, input or any unrecognized step ends setup before
it runs. The runtime must persist the pending intent before allowing such a step.

For this option a failed child can report checkpointState as setup, pending, verified
or unknown. The returned status is diagnostic only. Never authorize a replay from
a log or previous result. On re-entry the runtime checks the actual file under lock.
Only an intact setup record can restart setup. Pending and completed receipts retain
the normal verification rules. Do not switch the option on an existing stage or reuse a
receipt from another runtime format. Never use it to retry a URL that performs a change.
