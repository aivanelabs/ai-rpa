---
{
  "schemaVersion": 1,
  "operationType": "win.screenshot.capture",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Capture Windows screenshot",
  "description": "Capture the screen, a window, or a Windows UI element and return image data.",
  "category": "windows.screenshot",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "captureTarget",
      "type": "string",
      "required": true,
      "enumValues": [
        "screen",
        "window",
        "element"
      ],
      "description": "Use window with a top-level locator and includeCursor false to capture the protected window content independently of full desktop capture."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Stable locator used when captureTarget is window or element."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
    },
    {
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by win.element.get. Prefer locator for recorded and restartable workflows."
    },
    {
      "name": "path",
      "type": "string",
      "description": "Optional output file path. Required when returnData is false."
    },
    {
      "name": "returnData",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Return inline Base64 image data. Set false with path for very large captures."
    },
    {
      "name": "imageFormat",
      "type": "string",
      "defaultValue": "png",
      "enumValues": [
        "png",
        "jpeg"
      ],
      "description": "Image format."
    },
    {
      "name": "includeCursor",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": false,
      "description": "Include the mouse cursor in the captured image."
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
      "defaultValue": 0,
      "description": "Delay after the operation completes, in milliseconds."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "conditionalOneOfRequired": [
      {
        "conditionParam": "captureTarget",
        "conditionValue": "window",
        "requiredParams": [
          "window",
          "locator"
        ]
      },
      {
        "conditionParam": "captureTarget",
        "conditionValue": "element",
        "requiredParams": [
          "element",
          "locator"
        ]
      }
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Capture Windows screenshot{target}{value}{output}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "element",
            "window",
            "path"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "captureTarget"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "output": {
          "param": "outputVariable",
          "kind": "value",
          "prefix": " -> "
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

# win.screenshot.capture

Capture the screen, a window, or a Windows UI element and return image data.

For an individual window without the cursor, AIVane checks the selected window and its controls before
and after rendering. Use a restored window without sensitive fields. A separate window capture may
still work when full-screen graphics capture is unavailable. Describe requires prior evidence from
`desktop screenshot` on the same locator. For complex windows, allow 30000 milliseconds for privacy checks.
