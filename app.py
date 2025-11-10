from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

# Simulated IoT device states
devices = {
    "fan": False,
    "light": False,
    "temperature": 28.5,
    "humidity": 65
}


@app.route("/")
def index():
    return render_template("index.html", devices=devices)


@app.route("/toggle/<device>")
def toggle(device):
    if device in devices:
        devices[device] = not devices[device]
    return redirect(url_for("index"))


@app.route("/update", methods=["POST"])
def update():
    devices["temperature"] = float(request.form.get("temperature"))
    devices["humidity"] = float(request.form.get("humidity"))
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
