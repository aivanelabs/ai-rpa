---
{
  "schemaVersion": 1,
  "operationType": "win.element.wait",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Wait for Windows element",
  "description": "Wait until a Windows UI element reaches the requested state.",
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
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by win.element.get. Prefer locator for recorded and restartable workflows."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
    },
    {
      "name": "state",
      "type": "string",
      "defaultValue": "exists",
      "enumValues": [
        "exists",
        "visible",
        "enabled",
        "selected",
        "checked",
        "hidden",
        "gone"
      ],
      "description": "Element state to wait for."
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
      "locator",
      "element"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Wait for Windows element{target}{value}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "element",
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

# win.element.wait

Wait until a Windows UI element reaches the requested state.

## Element lookup

The provider resolves the locator layer by layer and keeps every matching candidate, so a dead end under the first candidate does not hide a match under a later one. If the target window is minimized, the provider restores it before the lookup and lists it under `restoredWindows` in the step result. The `hidden` and `gone` states never restore a window.
