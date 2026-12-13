---
{
  "schemaVersion": 1,
  "operationType": "win.window.setState",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Set Windows window state",
  "description": "Minimize, maximize, or restore a desktop window.",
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
      "required": true,
      "enumValues": [
        "normal",
        "minimized",
        "maximized"
      ],
      "description": "Requested window state."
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
      "window",
      "locator"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Set Windows window state{target}{value}{postDelay}",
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

# win.window.setState

Minimize, maximize, or restore a desktop window.
