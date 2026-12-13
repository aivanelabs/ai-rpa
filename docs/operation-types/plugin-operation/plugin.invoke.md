---
{"schemaVersion":1,"operationType":"plugin.invoke","executorClass":"aivane.plugin.operation.PluginInvokeExecutor",
 "displayName":"Plugin operation","category":"plugin","platforms":["windows","linux","macos"],
 "executionTargets":["hosted-browser","windows","linux","macos"],
 "description":"Run one locked operation of an installed AIVane plugin release. Pure-data actions run in an isolated Worker; V3 HTTP actions execute in the trusted host using an explicitly bound local connection. The step pins the operation id and contract version; the exact release is chosen in the editor when the automation is saved and fixed by the published run bundle's plugin lock.",
 "parameters":[
  {"name":"connectionSlot","type":"string","required":false,"description":"V3 only: required literal logical slot matching the locked descriptor. Forbidden for V1/V2. A slot never contains a connection id or secret."},
  {"name":"operationId","type":"string","required":true,"description":"Literal plugin operation id, for example test.text.normalize. Variables are not allowed; the value is part of the release lock."},
  {"name":"contractVersion","type":"string","required":true,"description":"Literal contract version of the operation, for example 1.0.0. Variables are not allowed."},
  {"name":"inputs","type":"object","required":true,"description":"Operation input object. ${...} expressions inside are resolved first; the result is validated against the operation's input schema before the Worker or host action starts."},
  {"name":"outputVariable","variableBinding":"NAME","type":"string","default":"__plugin_result__","description":"Variable that receives the operation's string output. V3 returns the validated projection as one deterministic JSON string in output schema order; use json.parse in the next step."}],
 "constraints":{"rejectUnknownParams":true},
 "display":{"summary":{"template":"{operationId} {contractVersion} -> {outputVariable}","tokens":{"operationId":{"param":"operationId","kind":"value"},"contractVersion":{"param":"contractVersion","kind":"value"},"outputVariable":{"param":"outputVariable","kind":"value"}}}}}
---

# Plugin operation

Run a locked plugin operation in an isolated Worker on the hosted-browser target or, for an installed and enabled
local pure-data plugin, on this computer (Windows, Linux or macOS). A local run uses the exact release chosen when
the automation was saved and fails with a plain error if that release is disabled or uninstalled. Debug is not offered
for plugin steps.

Local V3 HTTP actions execute in the trusted host with bounded HTTPS requests and `single_no_retry`; they launch no
plugin Worker. Before running any workflow step, the host checks every required connection binding. In Settings >
Plugins, explicitly bind the exact release's declared slot to a compatible ready Bearer connection and confirm its
hosts, actions and resource grants. Installing or importing a package never binds a connection.

V3 requires the descriptor's literal `connectionSlot`; V1/V2 forbid it. The slot is a logical name, never a connection
ID, credential or expression. Changing the package requires separate approval and a new binding. Unbind or disconnect
denies subsequent use while leaving the saved automation editable. A request with an unknown outcome must be reviewed
before another run; it is never automatically retried to repair History. Hosted execution cannot inherit local bindings.
A distribution without the trusted HTTP adapter fails closed with `PLUGIN_HTTP_UNAVAILABLE`.
