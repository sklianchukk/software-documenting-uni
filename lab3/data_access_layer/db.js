
const sqlite3 = require("sqlite3").verbose()

const db = new sqlite3.Database(
    "./google_play_store.db"
)

db.serialize(() => {

    db.run(`
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            category TEXT,
            developer TEXT,
            rating REAL,
            downloads INTEGER
        )
    `)
})

module.exports = db