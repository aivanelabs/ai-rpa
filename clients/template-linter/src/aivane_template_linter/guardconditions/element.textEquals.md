---
{
  "conditionType": "element.textEquals",
  "displayName": "Text equals",
  "description": "Check whether element text equals the expected text.",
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
      "description": "Expected text."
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
        "property": "text",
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

# element.textEquals

Checks element text against an expected value.
