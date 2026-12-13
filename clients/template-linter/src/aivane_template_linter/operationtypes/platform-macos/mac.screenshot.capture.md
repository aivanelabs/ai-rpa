---
{
  "schemaVersion": 1,
  "operationType": "mac.screenshot.capture",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Capture macOS screenshot",
  "description": "Capture the screen, a window or a macOS accessibility element and return image data.",
  "category": "macos.screenshot",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "captureTarget",
      "type": "string",
      "enumValues": [
        "screen",
        "window",
        "element"
      ],
      "description": "Area to capture.",
      "required": true
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Stable locator used when captureTarget is window or element. Declarative macOS selector (version 1, platform macos) captured by the recorder: bundleId, an optional window condition and an accessibility path. It must not rely on a process id or window number."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by mac.window.wait. Use a locator for recovery across runs."
    },
    {
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by mac.element.get or mac.element.wait. Prefer locator for recorded and restartable workflows."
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
      "description": "Return inline Base64 image data. Set false with path for large captures."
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
      "description": "Variable name that receives the operation result.",
      "required": true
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
      "template": "Capture macOS screenshot{target}{value}{output}{postDelay}",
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

# mac.screenshot.capture

Capture through ScreenCaptureKit. AIVane's own windows are never in the image. Screen Recording must be granted to the AIVane automation helper; macOS can expire this permission, and the step then fails with `permission_denied` (`permission` is `screenRecording`).
