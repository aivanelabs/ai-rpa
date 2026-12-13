---
{
  "schemaVersion": 1,
  "operationType": "task.terminate",
  "executorClass": "aivane.core.executor.TaskTerminateExecutor",
  "displayName": "Terminate application",
  "description": "Terminate the current AIVane task successfully and skip all remaining workflow operations. This does not stop OS applications or target app processes.",
  "category": "FLOW_CONTROL",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "message",
      "type": "string",
      "required": false,
      "defaultValue": "Task terminated",
      "description": "Optional message to include in execution traces and debug output."
    }
  ],
  "display": {
    "summary": {
      "template": "Terminate task {message}",
      "tokens": {
        "message": {
          "param": "message",
          "kind": "value"
        }
      }
    }
  }
}
---

# task.terminate
