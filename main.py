import os
from flask import Flask, render_template, request
import requests
import smtplib
from dotenv import load_dotenv

load_dotenv()


posts = requests.get("https://api.npoint.io/1a6b2c59ea942309d952").json()
EMAIL = os.environ["EMAIL_ADDR"]

#be it the original app pass
PASS = os.environ["PASS"]
app = Flask(__name__)


@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["POST", "GET"])
def contact():
    if request.method == "POST":
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user= EMAIL, password= PASS)
            connection.sendmail(from_addr=EMAIL, to_addrs= EMAIL, msg= f"Subject:New Message\n\n"
                                                                       f"Name: {request.form["name"]}\n"
                                                                       f"Email: {request.form["email"]}\n"
                                                                       f"Phone Number: {request.form["phone"]}\n"
                                                                       f"Has said: {request.form["message"]}")
        return render_template("contact.html", msg_sent=True)

    return render_template("contact.html", msg_sent=False)


@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
