---
{
  "schemaVersion": 1,
  "operationType": "android.touch.swipe",
  "executorClass": "aivane.android.executor.AndroidElementSwipeExecutor",
  "displayName": "Android Swipe",
  "description": "Performs a swipe gesture on the Android screen or a specified element area.",
  "category": "android_automation",
  "platforms": [
    "android"
  ],
  "parameters": [
    {
      "name": "mode",
      "type": "enum",
      "description": "Sliding mode: coordinate, element, screen. If not specified, it will be automatically inferred based on area/type.",
      "enumValues": [
        "coordinate",
        "element",
        "screen"
      ]
    },
    {
      "name": "area",
      "type": "enum",
      "default": "screen",
      "description": "Sliding area: the entire screen or specified elements.",
      "enumValues": [
        "screen",
        "element"
      ]
    },
    {
      "name": "type",
      "type": "enum",
      "default": "direction",
      "description": "Sliding method: slide by direction or slide by coordinates.",
      "enumValues": [
        "direction",
        "coordinates"
      ]
    },
    {
      "name": "untilXPath",
      "type": "string",
      "description": "In direction mode, scroll only until this XPath is visible. Fail if it is still missing after twelve swipes."
    },
    {
      "name": "targetLabel",
      "type": "string",
      "description": "Name of the element to show if scrolling cannot find it."
    },
    {
      "name": "targetPackage",
      "type": "string",
      "description": "When scrolling until visible, fail if this package is not active."
    },
    {
      "name": "direction",
      "type": "enum",
      "default": "down",
      "description": "The sliding direction in directional mode.",
      "enumValues": [
        "up",
        "down",
        "left",
        "right"
      ]
    },
    {
      "name": "startX",
      "type": [
        "integer",
        "double",
        "string"
      ],
      "description": "Starting X coordinate in coordinate mode."
    },
    {
      "name": "startY",
      "type": [
        "integer",
        "double",
        "string"
      ],
      "description": "Starting Y coordinate in coordinate mode."
    },
    {
      "name": "endX",
      "type": [
        "integer",
        "double",
        "string"
      ],
      "description": "Ending X coordinate in coordinate mode."
    },
    {
      "name": "endY",
      "type": [
        "integer",
        "double",
        "string"
      ],
      "description": "Ending Y coordinate in coordinate mode."
    },
    {
      "name": "coordinateSpace",
      "type": "string",
      "default": "pixel",
      "enumValues": [
        "pixel",
        "normalized"
      ],
      "description": "Unit of startX/startY/endX/endY: pixel (whole pixels) or normalized (fractions 0..1 of the screen, or of the element's bounds when an element is given)."
    },
    {
      "name": "element",
      "type": "any",
      "description": "Element mode directly passes in an Element object or variable reference."
    },
    {
      "name": "xpath",
      "type": "string",
      "description": "Element mode uses XPath to locate Android elements."
    },
    {
      "name": "id",
      "type": "string",
      "description": "Element mode uses resource IDs to locate Android elements."
    },
    {
      "name": "text",
      "type": "string",
      "description": "Element mode uses text content to position Android elements."
    },
    {
      "name": "className",
      "type": "string",
      "description": "Element patterns use class names to locate Android elements."
    },
    {
      "name": "contentDescription",
      "type": "string",
      "description": "Element mode uses contentDescription to locate Android elements."
    },
    {
      "name": "elementName",
      "type": "string",
      "description": "Element pattern The element name read from elements.json."
    },
    {
      "name": "waitFor",
      "type": [
        "integer",
        "string"
      ],
      "default": 0,
      "description": "The maximum length of time to wait for an element to appear, in milliseconds."
    },
    {
      "name": "duration",
      "type": [
        "integer",
        "string"
      ],
      "default": 300,
      "description": "Slide duration, in milliseconds."
    },
    {
      "name": "distance",
      "type": [
        "double",
        "integer",
        "string"
      ],
      "default": 0.5,
      "description": "The ratio of sliding distance to area size in direction mode."
    },
    {
      "name": "visibleOnly",
      "type": "boolean",
      "default": true,
      "description": "When true, only visible elements are eligible for single-element lookup in element mode. Set it to false to allow off-screen matches."
    }
  ],
  "constraints": {
    "conditionalRequired": [
      {
        "conditionParam": "mode",
        "conditionValue": "coordinate",
        "requiredParams": [
          "startX",
          "startY",
          "endX",
          "endY"
        ]
      }
    ],
    "conditionalOneOfRequired": [
      {
        "conditionParam": "mode",
        "conditionValue": "element",
        "requiredParams": [
          "element",
          "xpath",
          "id",
          "text",
          "contentDescription",
          "className",
          "elementName"
        ]
      }
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Swipe Android {direction}{target}{duration}{waitFor}",
      "tokens": {
        "direction": {
          "param": "direction",
          "kind": "value"
        },
        "target": {
          "firstOf": [
            "element",
            "xpath",
            "id",
            "text",
            "contentDescription",
            "className",
            "elementName"
          ],
          "kind": "locator",
          "prefix": " on "
        },
        "duration": {
          "param": "duration",
          "kind": "number",
          "prefix": ", duration ",
          "suffix": " ms",
          "whenNonDefault": true
        },
        "waitFor": {
          "param": "waitFor",
          "kind": "number",
          "prefix": ", wait ",
          "suffix": " ms",
          "whenNonDefault": true
        }
      }
    }
  }
}
---

# android.touch.swipe
