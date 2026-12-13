---
{
  "schemaVersion": 1,
  "operationType": "win.element.getAll",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Get Windows elements",
  "description": "Find all Windows UI elements matching a recorder-compatible locator.",
  "category": "windows.element",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "locator",
      "type": "object",
      "description": "Declarative locator object captured by the recorder. It must contain stable attributes and must not rely only on PID, HWND, or runtimeId."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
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
      "name": "maxResults",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 0,
      "description": "Maximum number of matching elements to return. Zero means no explicit limit."
    },
    {
      "name": "visibleOnly",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Return only visible matching elements."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable that receives a list of matching element snapshots, or an empty list if there are no matches. Each snapshot contains fields such as name and automationId directly."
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
      "template": "Get Windows elements{target}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "window"
          ],
          "kind": "locator",
          "prefix": " "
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

# win.element.getAll

Find all Windows UI elements matching a recorder-compatible locator.

## Element lookup

The provider resolves the locator layer by layer and keeps every matching candidate, so a dead end under the first candidate does not hide a match under a later one. If the target window is minimized, the provider restores it before the lookup and lists it under `restoredWindows` in the step result.
