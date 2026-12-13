---
{
  "schemaVersion": 1,
  "operationType": "return",
  "executorClass": "aivane.core.executor.ReturnExecutor",
  "displayName": "return",
  "description": "Terminate template execution early and return",
  "category": "FLOW_CONTROL",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "value",
      "type": "any",
      "required": false,
      "description": "Return value."
    }
  ],
  "display": {
    "summary": {
      "template": "Return {value}",
      "tokens": {
        "value": {
          "param": "value",
          "kind": "value"
        }
      }
    }
  }
}
---

# return
