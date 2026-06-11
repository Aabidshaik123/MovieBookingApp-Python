from flask import Flask, render_template, request

app = Flask(__name__)

movies = [
    {"name": "Avengers", "price": 250},
    {"name": "Interstellar", "price": 300},
    {"name": "Inception", "price": 280}
]

@app.route("/")
def home():
    return render_template("index.html", movies=movies)

@app.route("/book", methods=["POST"])
def book():
    movie = request.form["movie"]
    seats = request.form["seats"]

    total = int(seats) * next(
        m["price"] for m in movies if m["name"] == movie
    )

    return f"""
    <h1>Booking Successful 🎉</h1>
    <h2>Movie: {movie}</h2>
    <h2>Seats: {seats}</h2>
    <h2>Total Amount: ₹{total}</h2>
    <a href='/'>Back</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
