from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def temperature():

    temps = [30, 28, 35, 40, 22, 18, 25]

    total = 0

    for t in temps:
        total += t

    average = total / len(temps)

    max_temp = max(temps)
    min_temp = min(temps)

    return render_template(
        "index.html",
        temps=temps,
        average=average,
        max_temp=max_temp,
        min_temp=min_temp
    )


if __name__ == "__main__":
    app.run(debug=True)
