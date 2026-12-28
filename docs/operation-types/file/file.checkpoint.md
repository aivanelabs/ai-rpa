---
{
  "schemaVersion": 1,
  "operationType": "file.checkpoint",
  "executorClass": "aivane.file.executor.FileCheckpointExecutor",
  "displayName": "Resume a batch stage",
  "description": "Claim a change once, reconcile uncertain results and save a verified result for a later run in a persistent local folder.",
  "category": "file",
  "platforms": ["core"],
  "parameters": [
    {"name":"filePath","type":"string","required":true,"description":"Absolute path to a dedicated .checkpoint file in an existing persistent item folder. Use a separate path per stage."},
    {"name":"action","type":"string","required":true,"enumValues":["read","claim","verify"],"description":"Read state, claim a fresh change, or record evidence after independently verifying the change."},
    {"name":"key","type":"string","required":true,"description":"Stable non-secret identity including destination, inputs, item and stage. Changing it requires reconciliation."},
    {"name":"evidence","type":"string","description":"Required on verify. Stable confirmed result ID or reference. Never pass credentials or file contents."},
    {"name":"variableName","type":"string","required":true,"variableBinding":"NAME","description":"Result with state (missing, pending or verified), claimed (boolean) and evidence."}
  ],
  "constraints":{"rejectUnknownParams":true},
  "display":{"summary":{"template":"{action} progress in {filePath}","tokens":{"action":{"param":"action","kind":"value"},"filePath":{"param":"filePath","kind":"value"}}}}
}
---
# file.checkpoint

Only the first successful claim returns claimed=true. Use that result immediately and once.
On pending without a new claim, inspect the external result by stable identity.
If uncertain stop. On verified check the recorded output still belongs to this input before skipping.
Verify after business readback. An existing verified result cannot be replaced.
Never delete a pending record to retry a change. Keep the files with the batch between runs.
A missing file does not rule out an earlier action when files were moved or lost.
A checkpoint does not restore a browser tab or guarantee delivery by an external site.
