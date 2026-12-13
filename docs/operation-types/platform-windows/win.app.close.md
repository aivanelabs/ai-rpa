---
{
  "schemaVersion": 1,
  "operationType": "win.app.close",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Close Windows application",
  "description": "Close an attached or located desktop application.",
  "category": "windows.application",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "app",
      "type": "object",
      "description": "Transient application object returned by win.app.launch or win.app.attach."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Stable application locator used to recover the target when the transient reference is unavailable."
    },
    {
      "name": "closeMode",
      "type": "string",
      "defaultValue": "graceful",
      "enumValues": [
        "graceful",
        "force"
      ],
      "description": "Close strategy."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 10000,
      "description": "Maximum time allowed for the operation, in milliseconds."
    },
    {
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 200,
      "description": "Delay after the operation completes, in milliseconds."
    },
    {
      "name": "verify",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Whether to verify the requested state after the action."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "app",
      "locator"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Close Windows application{target}{value}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "app"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "closeMode"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "postDelay": {
          "param": "postDelayMs",
          "kind": "number",
          "prefix": ", delay ",
          "suffix": " ms",
          "whenNonDefault": true
        }
      }
    }
  }
}
---

# win.app.close

Close an attached or located desktop application.
