---
{
  "schemaVersion": 1,
  "operationType": "trycatch",
  "executorClass": "aivane.core.executor.TryCatchExecutor",
  "displayName": "Try-Catch-Finally executor",
  "description": "Try-Catch-Finally executor - provides structured error handling. A failed tryBranch is handled only by a non-empty catchBranch; an omitted or empty catchBranch rethrows the error after finallyBranch.",
  "category": "error_handling",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "tryBranch",
      "type": "array",
      "required": true,
      "description": "Operations to try."
    },
    {
      "name": "catchBranch",
      "type": "array",
      "required": false,
      "description": "Operations that run when tryBranch fails; the run then continues after the trycatch. Omitted or empty ([]) means no catch: the error propagates. To ignore an error, add at least one step here, such as console.write."
    },
    {
      "name": "finallyBranch",
      "type": "array",
      "required": false,
      "description": "Operations that always run after tryBranch and catchBranch."
    },
    {
      "name": "catchFilter",
      "type": "string",
      "required": false,
      "description": "Only capture specified error codes."
    }
  ],
  "constraints": {
    "nestedOperations": [
      "tryBranch",
      "catchBranch",
      "finallyBranch"
    ]
  },
  "display": {
    "summary": {
      "template": "Try {tryBranch} steps{catchBranch}{finallyBranch}",
      "tokens": {
        "tryBranch": {
          "kind": "number",
          "countOps": "tryBranch"
        },
        "catchBranch": {
          "kind": "number",
          "prefix": ", catch ",
          "suffix": " steps",
          "when": {
            "param": "catchBranch",
            "present": true
          },
          "countOps": "catchBranch"
        },
        "finallyBranch": {
          "kind": "number",
          "prefix": ", finally ",
          "suffix": " steps",
          "when": {
            "param": "finallyBranch",
            "present": true
          },
          "countOps": "finallyBranch"
        }
      }
    }
  }
}
---

# trycatch
