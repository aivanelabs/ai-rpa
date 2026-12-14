---
{
  "schemaVersion": 1,
  "operationType": "android.element.getAll",
  "executorClass": "aivane.android.executor.AndroidElementGetAllExecutor",
  "displayName": "Get Android elements in batches",
  "description": "Finds all matching Android UI elements based on the locator and returns a list of elements.",
  "category": "android_automation",
  "platforms": [
    "android"
  ],
  "parameters": [
    {
      "name": "loadedTableColumn",
      "type": "string",
      "description": "Read text from one column of all loaded rows in a visible Android grid. Use //*[@resource-id='tableId']/*/*[@index='0']//TextView for the first column and select only the text field."
    },
    {
      "name": "xpath",
      "type": "string",
      "description": "Locate Android elements using XPath."
    },
    {
      "name": "id",
      "type": "string",
      "description": "Locate Android elements using resource IDs."
    },
    {
      "name": "text",
      "type": "string",
      "description": "Position Android elements using text content."
    },
    {
      "name": "className",
      "type": "string",
      "description": "Locate Android elements using class names."
    },
    {
      "name": "contentDescription",
      "type": "string",
      "description": "Use contentDescription to locate Android elements."
    },
    {
      "name": "elementName",
      "type": "string",
      "description": "Element name read from elements.json."
    },
    {
      "name": "variableName",
      "variableBinding": "NAME",
      "type": "string",
      "default": "elements",
      "description": "The variable name to hold the result list."
    },
    {
      "name": "fields",
      "type": "array",
      "description": "Return rows with the selected fields: text, resourceId, className, or contentDescription. Editable and password values are masked."
    },
    {
      "name": "requireMatches",
      "type": "boolean",
      "default": false,
      "description": "Fail the step when no elements match or the count is outside minCount and maxCount."
    },
    {
      "name": "targetLabel",
      "type": "string",
      "description": "Name of the expected result to show when a required read fails."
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
      "name": "minCount",
      "type": [
        "integer",
        "string"
      ],
      "default": 0,
      "description": "The minimum number of matches required; if insufficient, an empty list is returned."
    },
    {
      "name": "maxCount",
      "type": [
        "integer",
        "string"
      ],
      "description": "The maximum number of results returned."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "loadedTableColumn",
      "xpath",
      "id",
      "text",
      "className",
      "contentDescription",
      "elementName"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Find Android elements {target}{output}{waitFor}{minCount}{maxCount}",
      "tokens": {
        "target": {
          "firstOf": [
            "element",
            "loadedTableColumn",
            "xpath",
            "id",
            "text",
            "contentDescription",
            "className",
            "elementName"
          ],
          "kind": "locator"
        },
        "output": {
          "firstOf": [
            "variableName"
          ],
          "kind": "value",
          "prefix": " -> "
        },
        "waitFor": {
          "param": "waitFor",
          "kind": "number",
          "prefix": ", wait ",
          "suffix": " ms",
          "whenNonDefault": true
        },
        "minCount": {
          "param": "minCount",
          "kind": "number",
          "prefix": ", min ",
          "whenNonDefault": true
        },
        "maxCount": {
          "param": "maxCount",
          "kind": "number",
          "prefix": ", max "
        }
      }
    }
  }
}
---

# android.element.getAll
