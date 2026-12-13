---
{"schemaVersion":1,"operationType":"web.element.get","executorClass":"aivane.browser.executor.WebElementGetExecutor","displayName":"Get element (web)","description":"Create a reusable web element object from a locator.","category":"web.element","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"element","type":"WEB_ELEMENT","required":true,"description":"Web element locator."},{"name":"output","variableBinding":"NAME","type":"WEB_ELEMENT","required":true,"default":"web_element","description":"Variable that receives the element object.","ui":{"output":true}},{"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds."}],"constraints":{"rejectUnknownParams":true}}
---

# web.element.get
