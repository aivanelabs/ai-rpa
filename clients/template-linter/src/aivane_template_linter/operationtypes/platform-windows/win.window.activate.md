---
{
  "schemaVersion": 1,
  "operationType": "win.window.activate",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Activate Windows window",
  "description": "Bring a desktop window to the foreground and give it input focus.",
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
      "name": "interactionMode",
      "type": "string",
      "defaultValue": "auto",
      "enumValues": [
        "auto",
        "uia",
        "physical"
      ],
      "description": "Interaction backend. auto prefers semantic UI Automation and falls back to physical input when appropriate."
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
      "template": "Activate Windows window{target}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "window"
          ],
          "kind": "locator",
          "prefix": " "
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

# win.window.activate

Bring a desktop window to the foreground and give it input focus.
