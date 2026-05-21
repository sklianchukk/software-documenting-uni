
const AppService = require("./business_layer/appService")

const service = new AppService()

const apps = service.getApps()

console.log(apps)