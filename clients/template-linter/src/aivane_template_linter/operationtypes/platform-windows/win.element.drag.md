---
{
  "schemaVersion": 1,
  "operationType": "win.element.drag",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Drag Windows element",
  "description": "Drag a Windows UI element to another recorder-captured target.",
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
      "name": "target",
      "type": "object",
      "required": true,
      "description": "Target locator or transient element object. Prefer a stable locator in recorded workflows."
    },
    {
      "name": "sourceAnchor",
      "type": "string",
      "defaultValue": "center",
      "enumValues": [
        "center",
        "topLeft",
        "top",
        "topRight",
        "left",
        "right",
        "bottomLeft",
        "bottom",
        "bottomRight"
      ],
      "description": "Anchor point used within the target bounds."
    },
    {
      "name": "targetAnchor",
      "type": "string",
      "defaultValue": "center",
      "enumValues": [
        "center",
        "topLeft",
        "top",
        "topRight",
        "left",
        "right",
        "bottomLeft",
        "bottom",
        "bottomRight"
      ],
      "description": "Anchor point used within the target bounds."
    },
    {
      "name": "durationMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 500,
      "description": "Drag duration, in milliseconds."
    },
    {
      "name": "interactionMode",
      "type": "string",
      "defaultValue": "physical",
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
      "description": "Maximum time allowed for the operation, in milliseconds. A missing element is looked up again every 150 ms for most of this time; the last 20% (at most 2 seconds) is kept for the action."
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
      "locator",
      "element"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Drag Windows element{target}{postDelay}",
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

# win.element.drag

Drag a Windows UI element to another recorder-captured target.

## Element lookup

The provider resolves the locator layer by layer and keeps every matching candidate, so a dead end under the first candidate does not hide a match under a later one. If the first candidate at every layer leads to the element, that element is used, as before. Otherwise the locator must match exactly one element; several matches fail with `element_ambiguous`. A missing element is looked up again within `timeoutMs` and then fails with `element_not_found`, naming the first path node that matched nothing.

If the target window is minimized (for example a UWP app such as Calculator, which exposes no controls while minimized), the provider restores it before the lookup and lists it under `restoredWindows` in the step result. Keep `win.window.activate` as the explicit step that brings the window to the foreground.
