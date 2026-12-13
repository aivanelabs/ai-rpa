---
{
  "schemaVersion": 1,
  "operationType": "mac.window.activate",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Activate macOS window",
  "description": "Bring a macOS application window to the front and give it keyboard focus.",
  "category": "macos.window",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by mac.window.wait. Use a locator for recovery across runs."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "macOS selector (version 1, platform macos) with bundleId and an optional window condition. Its path, if any, is ignored."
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
      "template": "Activate macOS window{target}{postDelay}",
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

# mac.window.activate

Activate the application and raise the window. The helper confirms that the application is frontmost and the window is focused; otherwise the step fails with `activation_failed`.

## Outcome

A failure the helper reports is a definite failure and says whether input reached the target (`dispatch` is `none` or `dispatched`). If the helper stops answering after the request was sent, the step fails with `provider_unresponsive`, `outcome` is `unknown` and `dispatch` is `unknown`: check the application before repeating the step. The helper connection is then restarted.
