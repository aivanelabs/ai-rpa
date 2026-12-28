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
      "description": "For one complete public state label, select [{\"field\":\"text\",\"trueLabel\":\"Ready\",\"falseLabel\":\"Pending\"}]. The result is the string True or False only on an exact, case-sensitive match. Unknown states, missing labels, incomplete labels and multiple matches fail. For a compound label also specify subject and one literal separator. For example, {\"field\":\"contentDescription\",\"trueLabel\":\"Open\",\"falseLabel\":\"Closed\",\"subject\":\"Gate A\",\"before\":\": \"} reads the state before the separator and requires the complete subject after it. Use after for the opposite order. Select the same object in either state. Do not filter the locator on the answer. Return rows of text, resourceId, className or contentDescription. Editable and password values are masked. To return part of one public label, specify one object with field (text or contentDescription) and one literal before or after delimiter, for example [{\"field\":\"text\",\"after\":\"Total: \"}]. The read requires one matching element and exactly one occurrence of the delimiter. The result is trimmed, must be nonempty, and keeps its original field name. To count matching visible public labels in a complete list, use [{\"field\":\"text\",\"aggregate\":\"count\"}]. Select one nonempty label per qualifying row. Duplicate labels on separate rows count separately. No matches or an incomplete label fails the read. Do not use a single page as a total for a longer list. To count items in one complete public label with one item per line, use [{\"field\":\"text\",\"countLinesAfter\":\"Tags:\"}]. The heading must occur exactly once on its own line and end with a colon. The count ends at a blank line, the next line ending with a colon, or the end of the label. Missing, empty or ambiguous sections fail. Replay returns the current count as a decimal string. To convert an elapsed duration, use [{\"field\":\"text\",\"durationFormat\":\"H:mm:ss\",\"unit\":\"seconds\"}]. Choose H:mm:ss or m:ss only for known elapsed durations, never times of day. Set unit to hours, minutes or seconds. A single optional before or after literal can isolate the duration within a label. Missing or repeated delimiters, incomplete durations and non-whole target units fail without rounding. Add \"aggregate\":\"sum\" to a duration field only for a complete selection in the current view. It sums seconds across every matching visible label before converting to one whole value, counting identical rows separately. A missing, unreadable or malformed row fails the read. It does not scroll or infer values from other pages. To convert one visible nonnegative length use [{\"field\":\"text\",\"lengthUnit\":\"cm\",\"decimalSeparator\":\".\",\"places\":1}]. Use mm, cm, m, km, in, ft, yd or mi. Supply the displayed decimal separator (dot or comma), with the other symbol optional for thousands grouping, and 0 to 6 decimal places. Optional after and before literals must each occur once and isolate the number including its unit. For a complete visible list, add \"aggregate\":\"sum\" to include one displayed length per matching row. Different supported units are allowed with a common decimal separator. All rows must be readable. Exclude subtotals and never treat one page as the whole list. The sum is rounded only after conversion to the requested unit. Conversion rounds the displayed value once, half up, and does not recover missing precision. The output is a decimal string with no trailing fractional zeros."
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
