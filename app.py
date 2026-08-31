from flask import Flask, render_template, request

app = Flask(__name__)
@app.route("/robots.txt")
def robots():
    return app.send_static_file("robots.txt")


@app.route("/sitemap.xml")
def sitemap():
    return app.send_static_file("sitemap.xml")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/diamond-bay")
def diamond_bay():
    return render_template("properties/diamond-bay.html")


@app.route("/kikambala")
def kikambala():
    return render_template("properties/kikambala.html")


@app.route("/bofa")
def bofa():
    return render_template("properties/bofa.html")


@app.route("/inquiry", methods=["POST"])
def inquiry():

    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    property_name = request.form.get("property")
    message = request.form.get("message")

    with open("inquiries.txt", "a", encoding="utf-8") as file:
        file.write("\n------------------------------\n")
        file.write(f"Name: {name}\n")
        file.write(f"Phone: {phone}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Property: {property_name}\n")
        file.write(f"Message: {message}\n")

    return """
    <h2>Thank you for your inquiry!</h2>
    <p>Quantum Capital Properties will get back to you shortly.</p>
    <a href="/">Return to website</a>
    """


if __name__ == "__main__":
    app.run(debug=True)