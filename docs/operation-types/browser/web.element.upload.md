---
{"schemaVersion":1,"operationType":"web.element.upload","executorClass":"aivane.browser.executor.WebElementUploadExecutor","displayName":"Upload file (web)","description":"Set a local file on a web file-input element without pausing for a native file picker.","category":"web.element","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"element","type":"WEB_ELEMENT","required":true,"description":"File-input element."},{"name":"file","type":"STRING","required":true,"description":"Absolute path or path relative to the Application directory."},{"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds."}],"constraints":{"rejectUnknownParams":true}}
---

# web.element.upload
