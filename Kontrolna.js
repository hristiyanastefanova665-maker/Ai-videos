// 1
use library

// 2
db.books.insertMany([
  { title: "Dune", author: "Frank Herbert", pages: 600, genre: "Sci-Fi" },
  { title: "The Hobbit", author: "J.R.R. Tolkien", pages: 310, genre: "Fantasy" },
  { title: "It", author: "Stephen King", pages: 200, genre: "Horror" }
])

// 3
db.books.find()

// 4
db.books.find({ genre: "Fantasy" })

// 5
db.books.find({ pages: { $gt: 300 } })

// 6
db.books.find({}, { title: 1, author: 1, _id: 0 })

// 7
db.books.updateOne({ title: "Dune" }, { $set: { genre: "Classic Sci-Fi" } })

// 8
db.books.deleteOne({ title: "It" })

// 9
db.books.countDocuments({ pages: 200 })

// 10
db.books.find().sort({ pages: 1 })

// 11
db.books.aggregate([
  { $group: { _id: "$genre", avgPages: { $avg: "$pages" } } }
])
