---
{
  "conditionType": "element.valueEquals",
  "displayName": "Value equals",
  "description": "Check whether an element value equals the expected value. Browser contenteditable elements and textboxes without a value property use normalized text.",
  "category": "Element",
  "platforms": ["browser", "android"],
  "parameters": [
    {
      "name": "name",
      "type": "STRING",
      "required": false,
      "description": "Optional check name."
    },
    {
      "name": "platform",
      "type": "ENUM",
      "required": false,
      "defaultValue": "auto",
      "enumValues": ["auto", "browser", "android"],
      "description": "Target platform. Auto selects browser when selector is present, otherwise Android for XPath."
    },
    {
      "name": "selector",
      "type": "STRING",
      "required": false,
      "description": "Browser selector."
    },
    {
      "name": "xpath",
      "type": "STRING",
      "required": false,
      "description": "Android XPath locator."
    },
    {
      "name": "expected",
      "type": ["STRING", "INTEGER", "DOUBLE", "BOOLEAN"],
      "required": true,
      "description": "Expected value."
    },
    {
      "name": "timeoutMs",
      "type": "INTEGER",
      "required": false,
      "defaultValue": 10000,
      "description": "Probe timeout in milliseconds."
    }
  ],
  "probes": {
    "browser": {
      "operationType": "web.element.get_details",
      "outputParameter": "output",
      "resultKind": "value",
      "parameters": {
        "browser": "${web_page}",
        "element": "${selector}",
        "property": "value",
        "output": "${__probeOutput}",
        "timeout": "${timeoutSeconds}"
      }
    },
    "android": {
      "operationType": "android.element.getAttribute",
      "outputParameter": "targetVariable",
      "resultKind": "value",
      "parameters": {
        "xpath": "${xpath}",
        "attribute": "text",
        "targetVariable": "${__probeOutput}",
        "waitFor": "${timeoutMs}"
      }
    }
  },
  "assertion": {
    "comparator": "equals",
    "expectedField": "expected"
  },
  "sensitiveHints": ["password", "secret", "token", "cookie", "authorization"]
}
---

# element.valueEquals

Checks a current element value against an expected value. Browser probes read the live `value` property when present. For contenteditable elements and elements with `role="textbox"` that lack this property, the probe reads the rendered text, trims it, and collapses whitespace runs to a single space before comparing it to `expected`.
