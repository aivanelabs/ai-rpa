---
{
  "schemaVersion": 1,
  "operationType": "win.mouse.move",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Move Windows mouse",
  "description": "Move the pointer to a screen, window-relative, or current-position-relative coordinate.",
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
      "required": true,
      "description": "Horizontal coordinate or delta."
    },
    {
      "name": "y",
      "type": [
        "integer",
        "string"
      ],
      "required": true,
      "description": "Vertical coordinate or delta."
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
      "name": "durationMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 300,
      "description": "Pointer movement duration, in milliseconds."
    },
    {
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 0,
      "description": "Delay after the operation completes, in milliseconds."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Move Windows mouse{target}{value}{postDelay}",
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
            "x",
            "y"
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

# win.mouse.move

Move the pointer to a screen, window-relative, or current-position-relative coordinate.
