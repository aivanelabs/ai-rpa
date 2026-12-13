---
{
  "schemaVersion": 1,
  "operationType": "win.window.wait",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Wait for Windows window",
  "description": "Wait until a desktop window reaches the requested state.",
  "category": "windows.window",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Stable fallback locator for the target window."
    },
    {
      "name": "state",
      "type": "string",
      "defaultValue": "exists",
      "enumValues": [
        "exists",
        "visible",
        "active",
        "closed"
      ],
      "description": "Window state to wait for."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 30000,
      "description": "Maximum time allowed for the operation, in milliseconds."
    },
    {
      "name": "pollIntervalMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 250,
      "description": "Polling interval, in milliseconds."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "window",
      "locator"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Wait for Windows window{target}{value}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "window"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "state"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "output": {
          "param": "outputVariable",
          "kind": "value",
          "prefix": " -> "
        }
      }
    }
  }
}
---

# win.window.wait

Wait until a desktop window reaches the requested state.
