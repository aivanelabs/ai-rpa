---
{"schemaVersion":1,"operationType":"web.browser.execute_javascript","executorClass":"aivane.browser.executor.WebBrowserExecuteJavascriptExecutor","displayName":"Run JavaScript","description":"Run JavaScript on a web page and optionally save its result.","category":"web","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"script","type":"STRING","required":true,"description":"JavaScript source."},{"name":"world","type":"ENUM","default":"isolated","enumValues":["isolated","main"],"description":"Execution world."},{"name":"output","variableBinding":"NAME","type":"STRING","description":"Variable that receives the result.","ui":{"output":true}}],"constraints":{"rejectUnknownParams":true}}
---

# web.browser.execute_javascript
