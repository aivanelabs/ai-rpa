---
{
  "schemaVersion": 1,
  "operationType": "win.mouse.click",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Click Windows mouse",
  "description": "Click at the current pointer position or at an optional coordinate.",
  "category": "windows.input",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "x",
      "type": [
        "integer",
        "string"
      ],
      "description": "Optional horizontal coordinate."
    },
    {
      "name": "y",
      "type": [
        "integer",
        "string"
      ],
      "description": "Optional vertical coordinate."
    },
    {
      "name": "coordinateSpace",
      "type": "string",
      "defaultValue": "screen",
      "enumValues": [
        "screen",
        "window",
        "current"
      ],
      "description": "Coordinate reference space."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
    },
    {
      "name": "button",
      "type": "string",
      "defaultValue": "left",
      "enumValues": [
        "left",
        "right",
        "middle"
      ],
      "description": "Mouse button."
    },
    {
      "name": "clickCount",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 1,
      "description": "Number of clicks."
    },
    {
      "name": "modifierKeys",
      "type": "array",
      "description": "Modifier keys held while clicking."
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
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Click Windows mouse{target}{value}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "window"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "button",
            "clickCount"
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

# win.mouse.click

Click at the current pointer position or at an optional coordinate.
