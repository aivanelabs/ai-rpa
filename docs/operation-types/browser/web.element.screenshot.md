---
{"schemaVersion":1,"operationType":"web.element.screenshot","executorClass":"aivane.browser.executor.WebElementScreenshotExecutor","displayName":"Capture element (web)","description":"Capture one web element as an image.","category":"web.element","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"element","type":"WEB_ELEMENT","required":true,"description":"Web element."},{"name":"path","type":"STRING","description":"Optional output file path."},{"name":"output","variableBinding":"NAME","type":"STRING","description":"Optional variable that receives Base64 image data.","ui":{"output":true}},{"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds."}],"constraints":{"rejectUnknownParams":true}}
---

# web.element.screenshot
