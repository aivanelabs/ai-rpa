---
{
  "schemaVersion": 1,
  "operationType": "mac.window.wait",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Wait for macOS window",
  "description": "Wait until a macOS application window reaches the requested state.",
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
      "name": "state",
      "type": "string",
      "defaultValue": "exists",
      "enumValues": [
        "exists",
        "focused",
        "gone"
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
      "template": "Wait for macOS window{target}{value}{output}",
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

# mac.window.wait

Wait until the window exists, is focused, or is gone. The output variable receives the transient window object (`windowId`, `title`, `frame`, `focused`, `minimized`) for later window steps in the same run.
