---
{
  "schemaVersion": 1,
  "operationType": "win.element.get",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Get Windows element",
  "description": "Find one Windows UI element through a recorder-compatible locator and return a transient element object.",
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
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable that receives the matched element snapshot directly. With outputVariable \"matchedElement\", read its name with ${matchedElement.name}. A lookup with no match reports found=false in the step result."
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
      "template": "Get Windows element{target}{output}",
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

# win.element.get

Find one Windows UI element through a recorder-compatible locator and return a transient element object.

## Element lookup

The provider resolves the locator layer by layer and keeps every matching candidate, so a dead end under the first candidate does not hide a match under a later one. If the target window is minimized, the provider restores it before the lookup and lists it under `restoredWindows` in the step result. When several elements match, the first one in tree order is returned.
