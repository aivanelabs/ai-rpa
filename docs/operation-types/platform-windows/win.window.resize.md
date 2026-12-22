---
{
  "schemaVersion": 1,
  "operationType": "win.window.resize",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Resize Windows client area",
  "description": "Resize the usable content of one restored top-level window and verify its exact size in physical pixels.",
  "category": "windows.window",
  "platforms": ["windows"],
  "parameters": [
    {
      "name": "window",
      "type": "object",
      "description": "Transient window reference from win.window.get. Pass a locator too for a reusable automation."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Complete top-level window locator with an empty path. Describe requires the locator verified by desktop resize."
    },
    {
      "name": "width",
      "type": ["integer", "string"],
      "required": true,
      "description": "Client width from 1 through 8192 physical pixels."
    },
    {
      "name": "height",
      "type": ["integer", "string"],
      "required": true,
      "description": "Client height from 1 through 8192 physical pixels."
    },
    {
      "name": "outputVariable",
      "type": "string",
      "variableBinding": "NAME",
      "description": "Receives clientBounds, dpi and exact after verification."
    },
    {
      "name": "timeoutMs",
      "type": ["integer", "string"],
      "defaultValue": 10000,
      "description": "Maximum time allowed for the operation, in milliseconds."
    },
    {
      "name": "postDelayMs",
      "type": ["integer", "string"],
      "defaultValue": 200,
      "description": "Delay after resizing in milliseconds, allowing the app to lay out its contents."
    }
  ],
  "constraints": {
    "oneOfRequired": ["window", "locator"],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Resize Windows client area{target}{width}{height}{output}",
      "tokens": {
        "target": { "firstOf": ["locator", "window"], "kind": "locator", "prefix": " " },
        "width": { "param": "width", "kind": "number", "prefix": " to " },
        "height": { "param": "height", "kind": "number", "prefix": " × " },
        "output": { "param": "outputVariable", "kind": "value", "prefix": " -> " }
      }
    }
  }
}
---

# win.window.resize

Set the client area of a restored top-level window without moving it or changing focus.
If the application clamps its size, the step fails with the measured dimensions. Use
`win.screenshot.capture` with `captureTarget: window` for a subsequent view of the full window.
