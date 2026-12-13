---
{
  "schemaVersion": 1,
  "operationType": "win.mouse.scroll",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Scroll Windows mouse",
  "description": "Scroll vertically or horizontally at the current pointer position or an optional coordinate.",
  "category": "windows.input",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "deltaY",
      "type": [
        "integer",
        "string"
      ],
      "required": true,
      "description": "Vertical scroll delta."
    },
    {
      "name": "deltaX",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 0,
      "description": "Horizontal scroll delta."
    },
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
      "template": "Scroll Windows mouse{target}{value}{postDelay}",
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
            "deltaY",
            "deltaX"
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

# win.mouse.scroll

Scroll vertically or horizontally at the current pointer position or an optional coordinate.
