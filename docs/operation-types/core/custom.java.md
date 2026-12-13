---
{
  "schemaVersion": 1,
  "operationType": "custom.java",
  "executorClass": "aivane.core.executor.CustomJavaExecutor",
  "displayName": "Custom Java code",
  "description": "Execute user-defined Java static methods. Supports parameter passing and return values. Users can create Java files in the application's custom directory and write static methods containing Map<String, Object> parameters.",
  "category": "customize",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "className",
      "type": "string",
      "required": true,
      "description": "The name of the Java class to load."
    },
    {
      "name": "methodName",
      "type": "string",
      "required": true,
      "description": "The name of the static method to be called."
    },
    {
      "name": "sourceFile",
      "type": "string",
      "required": true,
      "description": "Java source file path."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": false,
      "description": "The variable name to save the execution results."
    },
    {
      "name": "outputKey",
      "type": "string",
      "required": false,
      "description": "Extract only returns the value of the specified key in the Map."
    }
  ],
  "constraints": {
    "rejectUnknownParams": false
  },
  "display": {
    "summary": {
      "template": "Call Java {className}.{methodName} from {sourceFile}{output}",
      "tokens": {
        "className": {
          "param": "className",
          "kind": "value"
        },
        "methodName": {
          "param": "methodName",
          "kind": "value"
        },
        "sourceFile": {
          "param": "sourceFile",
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

# custom.java
