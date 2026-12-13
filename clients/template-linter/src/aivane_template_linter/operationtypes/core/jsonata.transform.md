---
{
  "schemaVersion": 1,
  "operationType": "jsonata.transform",
  "executorClass": "aivane.core.executor.JsonataTransformExecutor",
  "displayName": "JSONata transform",
  "description": "Query, filter, and transform JSON-compatible data using standard JSONata expressions. String inputs that contain JSON objects or arrays are parsed automatically.",
  "category": "data_processing",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "expression",
      "type": "string",
      "required": true,
      "description": "Standard JSONata expression."
    },
    {
      "name": "data",
      "type": "any",
      "required": true,
      "description": "Input to the JSONata expression. Objects and arrays can contain workflow references such as {\"city\": \"${city}\", \"rows\": \"${allRows}\"}. A whole-value reference keeps its type, so rows is passed as an array."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": false,
      "description": "The name of the variable that holds the conversion result."
    }
  ],
  "display": {
    "summary": {
      "template": "Transform data with JSONata {expression}{output}",
      "tokens": {
        "expression": {
          "param": "expression",
          "kind": "value"
        },
        "output": {
          "firstOf": [
            "outputVariable"
          ],
          "kind": "value",
          "prefix": " -> "
        }
      }
    }
  }
}
---

# jsonata.transform
