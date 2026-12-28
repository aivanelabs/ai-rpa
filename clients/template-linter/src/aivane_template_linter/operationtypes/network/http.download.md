---
{
  "schemaVersion": 1,
  "operationType": "http.download",
  "executorClass": "aivane.network.executor.HttpDownloadExecutor",
  "displayName": "HTTP File Download",
  "description": "Download an HTTP response directly to a local file path. On Android 10+, public shared media paths such as /storage/emulated/0/DCIM/... are written through MediaStore when the Android host bridge is registered.",
  "category": "network",
  "platforms": [
    "network"
  ],
  "parameters": [
    {
      "name": "url",
      "type": "string",
      "required": true,
      "description": "Download URL."
    },
    {
      "name": "filePath",
      "type": "string",
      "required": true,
      "description": "Target local file path. Parent directories are created automatically for normal file paths. Android public media paths are created through MediaStore."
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
      "name": "followRedirects",
      "type": "boolean",
      "default": true,
      "description": "Follow redirects for public downloads. Set false to fail on a redirect without requesting the next URL. Saved connections never follow redirects."
    },
    {
      "name": "sslVerify",
      "type": "boolean",
      "default": true,
      "description": "Whether to verify SSL certificates."
    },
    {
      "name": "overwrite",
      "type": "boolean",
      "default": true,
      "description": "Whether to replace the target file if it already exists."
    },
    {
      "name": "outputVariables",
      "variableBinding": "MAP_VALUES",
      "type": "object",
      "description": "Output mapping for multiple download result fields."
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
      "default": "filePath",
      "enumValues": [
        "statusCode",
        "filePath",
        "bytesWritten",
        "contentType",
        "contentLength",
        "elapsedTime",
        "success",
        "url",
        "headers",
        "full"
      ],
      "description": "Download result field to extract when outputVariable is used."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Download {url} to {filePath}{output}",
      "tokens": {
        "url": {
          "param": "url",
          "kind": "value"
        },
        "filePath": {
          "param": "filePath",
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
# http.download

Official OAuth references are restricted to supported built-in provider actions and cannot authorize generic HTTP
requests. Existing manually entered connections retain their allowed-URL and header rules.
