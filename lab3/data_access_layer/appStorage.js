
const db = require("./db")

class AppStorage {

    getAll(callback) {

        db.all(
            "SELECT * FROM applications",
            [],
            (err, rows) => {

                callback(rows)
            }
        )
    }

    getById(id, callback) {

        db.get(
            "SELECT * FROM applications WHERE id = ?",
            [id],
            (err, row) => {

                callback(row)
            }
        )
    }

    add(app, callback) {

        db.run(
            `
            INSERT INTO applications
            (title, category, developer, rating, downloads)
            VALUES (?, ?, ?, ?, ?)
            `,
            [
                app.title,
                app.category,
                app.developer,
                app.rating,
                app.downloads
            ],
            callback
        )
    }

    update(app, callback) {

        db.run(
            `
            UPDATE applications
            SET title = ?,
                category = ?,
                developer = ?,
                rating = ?,
                downloads = ?
            WHERE id = ?
            `,
            [
                app.title,
                app.category,
                app.developer,
                app.rating,
                app.downloads,
                app.id
            ],
            callback
        )
    }

    delete(id, callback) {

        db.run(
            "DELETE FROM applications WHERE id = ?",
            [id],
            callback
        )
    }
}

module.exports = AppStorage