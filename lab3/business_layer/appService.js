
const AppStorage = require("../data_access_layer/appStorage")

class AppService {

    constructor() {

        this.storage = new AppStorage()
    }

    getApps() {

        return this.storage.getAll()
    }

    getApp(id) {

        return this.storage.getById(id)
    }

    addApp(app) {

        this.storage.add(app)
    }

    updateApp(app) {

        this.storage.update(app)
    }

    deleteApp(id) {

        this.storage.delete(id)
    }
}

module.exports = AppService