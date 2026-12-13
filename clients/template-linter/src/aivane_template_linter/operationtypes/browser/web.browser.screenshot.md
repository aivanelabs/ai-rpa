---
{"schemaVersion":1,"operationType":"web.browser.screenshot","executorClass":"aivane.browser.executor.WebBrowserScreenshotExecutor","displayName":"Capture web page","description":"Capture the current web page as an image.","category":"web","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"full_page","type":"BOOLEAN","default":false,"description":"Capture the complete scrollable page."},{"name":"path","type":"STRING","description":"Optional output file path."},{"name":"output","variableBinding":"NAME","type":"STRING","description":"Optional variable that receives Base64 image data.","ui":{"output":true}},{"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds."}],"constraints":{"rejectUnknownParams":true}}
---

# web.browser.screenshot
