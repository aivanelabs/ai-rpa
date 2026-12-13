---
{
  "schemaVersion": 1,
  "operationType": "win.element.getDetails",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Get Windows element details",
  "description": "Read selected properties from a Windows UI element.",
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
      "name": "properties",
      "type": "array",
      "description": "Property names to read. When omitted, a standard recorder-friendly property set is returned."
    },
    {
      "name": "includeChildren",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": false,
      "description": "Include immediate child summaries in the result."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 10000,
      "description": "Maximum time allowed for the operation, in milliseconds. A missing element is looked up again every 150 ms for most of this time; the last 20% (at most 2 seconds) is kept for the action."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable that receives an object with properties (the requested values keyed by property name), element (the matched element snapshot), and children (immediate child snapshots, empty unless includeChildren is true). With properties [\"name\"] and outputVariable \"details\", read the name with ${details.properties.name}."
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
      "template": "Get Windows element details{target}{output}",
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

# win.element.getDetails

Read selected properties from a Windows UI element.

## Element lookup

The provider resolves the locator layer by layer and keeps every matching candidate, so a dead end under the first candidate does not hide a match under a later one. If the first candidate at every layer leads to the element, that element is used, as before. Otherwise the locator must match exactly one element; several matches fail with `element_ambiguous`. A missing element is looked up again within `timeoutMs` and then fails with `element_not_found`, naming the first path node that matched nothing.

If the target window is minimized (for example a UWP app such as Calculator, which exposes no controls while minimized), the provider restores it before the lookup and lists it under `restoredWindows` in the step result. Keep `win.window.activate` as the explicit step that brings the window to the foreground.
