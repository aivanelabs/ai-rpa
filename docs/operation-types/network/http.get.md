---
{
  "schemaVersion": 1,
  "operationType": "http.get",
  "executorClass": "aivane.network.executor.HttpGetExecutor",
  "displayName": "HTTP GET Request",
  "description": "Send an HTTP GET request and optionally include query parameters.",
  "category": "network",
  "platforms": [
    "network"
  ],
  "parameters": [
    {
      "name": "url",
      "type": "string",
      "required": true,
      "description": "Request URL."
    },
    {
      "name": "params",
      "type": "object",
      "description": "Query parameter object."
    },
    {
      "name": "connection",
      "type": "string",
      "description": "Id of a saved connection (Connections page). Its credential headers are added to the request; the final URL must be under the connection's allowed URL, redirects are not followed, headers cannot repeat the credential header, and sslVerify cannot be false.",
      "ui": {
        "widget": "connection",
        "connector": "http"
      }
    },
    {
      "name": "headers",
      "type": "object",
      "description": "Request header object."
    },
    {
      "name": "timeout",
      "type": [
        "integer",
        "string"
      ],
      "default": 30000,
      "description": "Request timeout in milliseconds."
    },
    {
      "name": "sslVerify",
      "type": "boolean",
      "default": true,
      "description": "Whether to verify SSL certificates."
    },
    {
      "name": "outputVariables",
      "variableBinding": "MAP_VALUES",
      "type": "object",
      "description": "Output mapping for multiple response fields."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name used for single-field output."
    },
    {
      "name": "outputKey",
      "type": "enum",
      "default": "body",
      "enumValues": [
        "statusCode",
        "body",
        "headers",
        "contentType",
        "contentLength",
        "elapsedTime",
        "success",
        "full"
      ],
      "description": "Response field to extract when outputVariable is used."
    }
  ],
  "display": {
    "summary": {
      "template": "GET {url}{output}{timeout}",
      "tokens": {
        "url": {
          "param": "url",
          "kind": "value"
        },
        "output": {
          "firstOf": [
            "outputVariable"
          ],
          "kind": "value",
          "prefix": " -> "
        },
        "timeout": {
          "param": "timeout",
          "kind": "number",
          "prefix": ", timeout ",
          "suffix": " ms",
          "whenNonDefault": true
        }
      }
    }
  }
}
---

# http.get

Official OAuth references are restricted to supported built-in provider actions and cannot authorize generic HTTP
requests. Existing manually entered connections retain their allowed-URL and header rules.
