from flask import Flask, render_template,request
import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

response=requests.get('https://api.npoint.io/536a6ca87ed3c00b3538')
response.raise_for_status()
blog_data=response.json()
# print(blog_data)

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html",blog_data=blog_data)

@app.route('/about')
def about_me():
    return render_template('about.html')

@app.route('/contact')
def contact_me():
    return render_template('contact.html',msg='Contact Me')

@app.route('/form-entry',methods=['POST','GET'])
def receive_data():
    if request.method == 'POST':
        data=request.form
        send_mail(data['name'],data['email'],data['phone'],data['message'])

        return render_template("contact.html",msg='Message sent successfully.')

@app.route("/post/<int:num>")
def blog_card(num):
    requested_post=None
    for blog in blog_data:
        if blog['id']==num:
            requested_post=blog
    return render_template('post.html', post=requested_post)

def send_mail(name,email,phone,message):
    OWN_EMAIL=os.getenv('MY_EMAIL')
    OWM_PASS=os.getenv('MY_PASSWORD')
    email_message = f"Subject:New Message\n\nName: {name}\nEmail: {email}\nPhone: {phone}\nMessage:{message}"
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=OWN_EMAIL, password=OWM_PASS)
        connection.sendmail(
            from_addr=OWN_EMAIL,
            to_addrs=OWN_EMAIL,
            msg=email_message.encode('utf-8')
        )

if __name__ == "__main__":
    app.run(debug=True)
