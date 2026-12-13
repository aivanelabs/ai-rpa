---
{
  "schemaVersion": 1,
  "operationType": "win.app.attach",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Attach to Windows application",
  "description": "Attach to a running desktop application through a stable declarative locator.",
  "category": "windows.application",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "locator",
      "type": "object",
      "description": "Stable application locator, such as executable identity plus window attributes. Do not use PID alone."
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
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 0,
      "description": "Delay after the operation completes, in milliseconds."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "allOfRequired": [
      "locator"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Attach to Windows application{target}{output}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "output": {
          "param": "outputVariable",
          "kind": "value",
          "prefix": " -> "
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

# win.app.attach

Attach to a running desktop application through a stable declarative locator.
