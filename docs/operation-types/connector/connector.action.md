---
{
  "schemaVersion": 1,
  "operationType": "connector.action",
  "executorClass": "aivane.connector.executor.ConnectorActionExecutor",
  "displayName": "Connector action",
  "description": "Call one action of a built-in connector (Notion, Airtable, Slack) with a saved connection.",
  "category": "connector",
  "platforms": [
    "windows",
    "linux",
    "macos"
  ],
  "parameters": [
    {
      "name": "connector",
      "type": "string",
      "required": true,
      "description": "Connector id, for example notion, airtable, slack or slack_webhook.",
      "ui": {
        "widget": "connector"
      }
    },
    {
      "name": "action",
      "type": "string",
      "required": true,
      "description": "Action id of the connector, for example pages.create.",
      "ui": {
        "widget": "connectorAction",
        "connectorParam": "connector"
      }
    },
    {
      "name": "connection",
      "type": "string",
      "required": true,
      "description": "Id of a saved connection of this connector (Connections page).",
      "ui": {
        "widget": "connection",
        "connectorParam": "connector"
      }
    },
    {
      "name": "input",
      "type": "object",
      "description": "Action parameters by name. ${...} expressions inside are resolved first; the values are then checked against the action's parameters (required, type, allowed values, no unknown names).",
      "ui": {
        "widget": "connectorInput",
        "connectorParam": "connector",
        "actionParam": "action"
      }
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "default": "__connector_result__",
      "description": "Variable that receives {status, data, outputs}: the HTTP status, the full JSON response and the action's named outputs."
    },
    {
      "name": "timeoutSeconds",
      "type": "integer",
      "allowedTypes": [
        "integer",
        "string"
      ],
      "default": 60,
      "description": "Timeout of each request attempt in seconds (1-600)."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "{connector} {action} -> {outputVariable}",
      "tokens": {
        "connector": {
          "param": "connector",
          "kind": "value"
        },
        "action": {
          "param": "action",
          "kind": "value"
        },
        "outputVariable": {
          "param": "outputVariable",
          "kind": "value"
        }
      }
    }
  }
}
---

# connector.action

Calls one action of a declarative connector. A connector is a JSON manifest in the `connector-catalog` module that
defines its authorization, base URL and actions; adding one needs no new OperationType.

| Connector | Actions | Read-only |
|---|---|---|
| `notion` | `users.me`, `databases.query`, `pages.create`, `pages.createUnderPage`, `blocks.children.append` | `users.me`, `databases.query` |
| `airtable` | `whoami`, `records.list`, `records.create`, `records.update` | `whoami`, `records.list` |
| `slack_webhook` | `connection.check`, `message.post` | `connection.check` (local format check only) |
| `slack` | `auth.test`, `conversations.list`, `chat.postMessage` | `auth.test`, `conversations.list` |

The secret stays in AIVane's connection store and is never part of the automation. Requests stay under the
connector's base URL, never follow redirects, and every message is scrubbed of the secret.

## Result

`outputVariable` receives `{status, data, outputs}`. `data` is the complete JSON response; `outputs` holds the
fields the manifest names, for example `${__connector_result__.outputs.id}` after `pages.create`. List actions return
only the first page and include the service's paging token (`nextCursor` or `offset`); pass it back as input to
read the next page.

## Errors and retries

Errors carry the HTTP status and the service's error code and message (at most 300 characters), never request
headers or the full response body. HTTP 429 is retried after `Retry-After` (at most 30 seconds; once for Notion and Slack Incoming Webhook, twice for legacy connectors); 5xx
responses are retried only for read-only actions, so network failures and 5xx never automatically replay a connector write. HTTP 401 marks the connection as
rejected: update its secret on the Connections page. Slack reports errors with `ok: false` and HTTP 200; such
responses fail the step.

## Example

```json
{
  "operationType": "connector.action",
  "parameters": {
    "connector": "notion",
    "action": "pages.create",
    "connection": "conn_notion",
    "input": {
      "databaseId": "${databaseId}",
      "properties": {"Name": {"title": [{"text": {"content": "${title}"}}]}}
    },
    "outputVariable": "page"
  }
}
```

Slack Incoming Webhook uses a secret saved URL and accepts only a plain-text `ok` response. Its format check makes no HTTP request. Paste-token connectors require local Desktop execution; hosted runs reject with `CAP2_CLOUD_CONNECTION_UNSUPPORTED` (`TODO(cap2-cloud)`).

## Official OAuth contract (default off)

Official onboarding uses one AIVane-owned app for Slack, Google and Notion. It adds no token, client-secret or
authorization parameters to this OperationType. Local variable-based connector/action/connection parameters keep
their existing behavior. Official cloud admission requires literal values for all three identity fields, including
inside control branches, guards and subtemplates; a variable default or ingress input cannot establish identity.

| Official connector | Actions under the minimum grant | Permission |
|---|---|---|
| `slack` | `auth.test`, `chat.postMessage` | Bot `chat:write`; supply a channel ID and invite the bot |
| `notion` | `users.me`, `blocks.children.append`, `pages.createUnderPage` | Insert content; no user information; selected parent pages |

Official `pages.createUnderPage` input is `{parentPageId:string, title:string, children?:array}` or the catalog shape `{pageId:string, properties:object, children?:array}` shared with the paste-token connection (mixing the two is rejected; the error names the expected fields). The trusted official
path calls `OfficialConnectorPolicy.normalizeInput` before the existing runner to map this input to the shipped
`pageId`/`properties` request template. Legacy manually entered Notion calls keep their existing input contract and
the pinned `Notion-Version: 2022-06-28`. Slack messages require nonempty text or blocks. Legacy channel listing,
database querying and database page creation remain available with their existing credentials and permissions.

Official cloud requests carry a separate identifier-only `officialConnectionBindings` array with exact fields
`{connectionRef, connector, officialConnectionId}` (canonical UUID; at most 20 distinct refs). It cannot overlap
legacy Google bindings or plugin slots. Private definitions retain logical refs only; public exports require
rebinding. Google official credentials remain restricted to the existing `spreadsheet.*` operations.

`ConnectorMetadataCatalog.exportOfficial` adds official metadata without changing the legacy catalog projection.
Metadata and the hosted capability profile grant no credential authority. `TODO(cap2-official-dispatch)`: E/F must
check the default-off `AIVANE_OFFICIAL_CONNECTIONS_ENABLED` gate, current private custody and the exact provider/action
pair on every dispatch before obtaining credentials. Independent parameter allowlists do not check action pairs.
The legacy scanner and private-run admission retain their existing refusal until that integration is installed.
