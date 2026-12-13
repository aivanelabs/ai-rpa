---
{
  "schemaVersion": 1,
  "operationType": "spreadsheet.table.write",
  "executorClass": "aivane.spreadsheet.executor.SpreadsheetTableWriteExecutor",
  "displayName": "Write spreadsheet table",
  "description": "Write a list of row objects to a CSV or XLSX file or a Google Sheets worksheet, replacing the table or appending rows to it.",
  "category": "spreadsheet",
  "platforms": [
    "windows",
    "linux",
    "macos"
  ],
  "parameters": [
    {
      "name": "rows",
      "type": "array",
      "required": true,
      "description": "Array of row objects, for example the records produced by web.extract.records."
    },
    {
      "name": "columns",
      "type": "array",
      "description": "Optional list of {field, header} objects selecting and ordering the output columns. header defaults to field. When omitted, the keys of the first row are used in their order."
    },
    {
      "name": "source",
      "type": "enum",
      "default": "file",
      "enumValues": [
        "file",
        "google_sheets"
      ],
      "description": "Where the table lives: a local file (filePath) or a Google Sheets spreadsheet (connection and spreadsheet)."
    },
    {
      "name": "filePath",
      "type": "string",
      "description": "Path of the .csv or .xlsx file to write. Missing parent folders are created. Required when source is file.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "in": [
            "",
            "file"
          ]
        }
      }
    },
    {
      "name": "connection",
      "type": "string",
      "description": "Id of a saved Google connection (Connections page). Required when source is google_sheets.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "equals": "google_sheets"
        },
        "widget": "connection",
        "connector": "google_sheets"
      }
    },
    {
      "name": "spreadsheet",
      "type": "string",
      "description": "Google Sheets link or file id. Required when source is google_sheets. AIVane can open only spreadsheets chosen with Choose Google Sheet.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "equals": "google_sheets"
        },
        "widget": "googleSheet",
        "connectionParam": "connection"
      }
    },
    {
      "name": "format",
      "type": "enum",
      "default": "auto",
      "enumValues": [
        "auto",
        "csv",
        "xlsx"
      ],
      "description": "File format. auto picks csv or xlsx from the file extension and fails for any other extension.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "in": [
            "",
            "file"
          ]
        }
      }
    },
    {
      "name": "mode",
      "type": "enum",
      "default": "overwrite",
      "enumValues": [
        "overwrite",
        "append"
      ],
      "description": "overwrite replaces the file (xlsx: the worksheet). append adds rows after the existing ones and fails when the existing header differs from the columns."
    },
    {
      "name": "sheetName",
      "type": "string",
      "description": "Worksheet name. Defaults to Sheet1 for xlsx files (ignored for csv). For google_sheets, the spreadsheet's first worksheet is used when omitted."
    },
    {
      "name": "csvBom",
      "type": "boolean",
      "default": true,
      "description": "Write a UTF-8 byte order mark at the start of a new csv file so Excel detects the encoding. Never written again when appending.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "in": [
            "",
            "file"
          ]
        }
      }
    },
    {
      "name": "output",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Optional variable that receives {path, rowCount, format}. rowCount is the number of rows written by this step."
    }
  ],
  "constraints": {
    "conditionalRequired": [
      {
        "conditionParam": "source",
        "conditionValue": "file",
        "requiredParams": [
          "filePath"
        ]
      },
      {
        "conditionParam": "source",
        "conditionValue": "google_sheets",
        "requiredParams": [
          "connection",
          "spreadsheet"
        ]
      }
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Write rows to {filePath}{output}",
      "tokens": {
        "filePath": {
          "kind": "value",
          "firstOf": [
            "filePath",
            "spreadsheet"
          ]
        },
        "output": {
          "firstOf": [
            "output"
          ],
          "kind": "value",
          "prefix": " -> "
        }
      }
    }
  }
}
---

# spreadsheet.table.write

Official Google OAuth retains the existing parameters and outputs. Its host-bound durable write journal covers the
logical operation and each subrequest, including append and overwrite. Ambiguous responses are not automatically
resent; reconcile the spreadsheet before explicitly starting a new run. File sources retain their behavior.

Creates the file (and its parent folders) when it does not exist. No key column and no earlier `spreadsheet.table.ensure` are needed.

CSV files use UTF-8, CRLF line endings and RFC 4180 quoting: a field containing a comma, a double quote, CR or LF is quoted and its quotes are doubled. XLSX files are written with Apache POI; appending rewrites the whole workbook and keeps the other worksheets.

Values: `null` becomes an empty cell, numbers become numeric cells (xlsx) or plain digits (csv), and nested objects or arrays are written as their JSON text. Everything else is written as text; no formula is ever written. In CSV files a string that starts with `=`, `+`, `-`, `@`, a tab or a carriage return is prefixed with `'` so spreadsheet applications do not run it as a formula. Numbers are never changed.

`append` on an existing, non-empty file does not write the header or the byte order mark again. It fails when the existing header differs from this step's headers; it never guesses a mapping.

Rows given as a JSON object or JSON array use the key order the host provides; pass `columns` when the order matters.

## Google Sheets

With `source: google_sheets`, `connection` names a saved Google connection and `spreadsheet` is the spreadsheet link
or file id; `format` and `csvBom` do not apply. The worksheet is created when missing. `overwrite` clears the
worksheet's values (its formatting stays) and writes the header and rows; `append` follows the same header rule as
files. Values are stored as given, so text starting with `=` stays text and is never run as a formula. `output.path`
is the spreadsheet link and `output.format` is `google_sheets`.
