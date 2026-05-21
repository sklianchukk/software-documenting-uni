
const AppService = require("../business_layer/appService")

const service = new AppService()

exports.index = (req, res) => {

    service.storage.getAll((apps) => {

        res.render("index", { apps })
    })
}

exports.showAdd = (req, res) => {

    res.render("add")
}

exports.add = (req, res) => {

    service.storage.add(req.body, () => {

        res.redirect("/")
    })
}

exports.showEdit = (req, res) => {

    service.storage.getById(
        req.params.id,
        (app) => {

            res.render("edit", { app })
        }
    )
}

exports.edit = (req, res) => {

    const app = {

        id: req.params.id,

        ...req.body
    }

    service.storage.update(app, () => {

        res.redirect("/")
    })
}

exports.delete = (req, res) => {

    service.storage.delete(
        req.params.id,
        () => {

            res.redirect("/")
        }
    )
}