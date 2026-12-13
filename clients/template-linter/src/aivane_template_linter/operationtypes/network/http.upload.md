---
{
  "schemaVersion": 1,
  "operationType": "http.upload",
  "executorClass": "aivane.network.executor.HttpUploadExecutor",
  "displayName": "File upload",
  "description": "Upload files to the server, supporting local files, Base64 data and URL query parameters.",
  "category": "network",
  "platforms": [
    "network"
  ],
  "parameters": [
    {
      "name": "url",
      "type": "string",
      "required": true,
      "description": "Upload interface URL."
    },
    {
      "name": "filePath",
      "type": "string",
      "description": "Local file path."
    },
    {
      "name": "base64",
      "type": "string",
      "description": "Base64 encoded file content."
    },
    {
      "name": "fileName",
      "type": "string",
      "description": "Upload file name."
    },
    {
      "name": "mimeType",
      "type": "string",
      "description": "MIME type."
    },
    {
      "name": "fieldName",
      "type": "string",
      "default": "file",
      "description": "multipart form field name."
    },
    {
      "name": "formData",
      "type": "object",
      "description": "Additional form fields."
    },
    {
      "name": "connection",
      "type": "string",
      "description": "Id of a saved connection (Connections page). Its credential headers are added to the request; the final URL must be under the connection's allowed URL, redirects are not followed, headers cannot repeat the credential header, sslVerify cannot be false, and auth cannot be used together.",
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
      "name": "auth",
      "type": "object",
      "description": "Authentication configuration object."
    },
    {
      "name": "queryParams",
      "type": "object",
      "description": "Query parameter object."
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
      "name": "sslVerify",
      "type": "boolean",
      "default": true,
      "description": "Whether to verify the certificate."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Output variable names."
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
      "description": "Response fields to extract."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "filePath",
      "base64"
    ]
  },
  "display": {
    "summary": {
      "template": "Upload {source} to {url}{output}{timeout}",
      "tokens": {
        "source": {
          "firstOf": [
            "filePath",
            "base64"
          ],
          "kind": "value"
        },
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
# http.upload

Official OAuth references are restricted to supported built-in provider actions and cannot authorize generic HTTP
requests. Existing manually entered connections retain their allowed-URL and header rules.
