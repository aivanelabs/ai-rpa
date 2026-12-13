---
{
  "schemaVersion": 1,
  "operationType": "http.post",
  "executorClass": "aivane.network.executor.HttpPostExecutor",
  "displayName": "POST request",
  "description": "Send HTTP POST request to submit data, supporting multiple content types such as JSON and forms.",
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
      "name": "body",
      "type": "any",
      "required": true,
      "description": "Request body."
    },
    {
      "name": "connection",
      "type": "string",
      "description": "Id of a saved connection (Connections page). Its credential headers are added to the request; the URL must be under the connection's allowed URL, redirects are not followed, headers cannot repeat the credential header, sslVerify cannot be false, and auth cannot be used together.",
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
      "description": "Request timeout, in milliseconds."
    },
    {
      "name": "followRedirects",
      "type": "boolean",
      "default": true,
      "description": "Whether to follow redirects."
    },
    {
      "name": "sslVerify",
      "type": "boolean",
      "default": true,
      "description": "Whether to verify the certificate."
    },
    {
      "name": "auth",
      "type": "object",
      "description": "Authentication configuration object."
    },
    {
      "name": "outputVariables",
      "variableBinding": "MAP_VALUES",
      "type": "object",
      "description": "Multifield output mapping."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Single field output variable name."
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
        "success",
        "full"
      ],
      "description": "The response fields to extract when outputting a single field."
    }
  ],
  "display": {
    "summary": {
      "template": "POST {url} with {body}{output}{timeout}",
      "tokens": {
        "url": {
          "param": "url",
          "kind": "value"
        },
        "body": {
          "param": "body",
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
# http.post

Official OAuth references are restricted to supported built-in provider actions and cannot authorize generic HTTP
requests. Existing manually entered connections retain their allowed-URL and header rules.
