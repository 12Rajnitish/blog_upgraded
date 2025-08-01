# Blog Upgraded Flask Project

This is a simple blog application built using Flask. It features multiple pages including home, about, contact, and individual posts. The site supports message submission through a contact form, which sends emails using `smtplib`.

## 🔧 Features

- 🏠 Home, About, Contact, and Post pages
- 📧 Contact form with email notification
- 🖼️ Static asset management (CSS, JS, images)
- 📁 Organized folder structure following Flask best practices

## 📁 Project Structure

```
blog_upgraded/
│
├── static/
│   └── assets/
│       ├── img/        # Images like about-bg.jpg, contact-bg.jpg
│       ├── css/        # CSS file (styles.css)
│       └── js/         # JavaScript file (scripts.js)
│
├── templates/          # HTML templates (about.html, contact.html, etc.)
│
├── server.py           # Main Flask application
├── .env                # Environment variables (not uploaded)
├── .gitignore          # Git ignore rules
└── requirements.txt    # List of dependencies
```

## 🛠️ Requirements

- Python 3.7+
- Flask
- python-dotenv

Install with:

```bash
pip install -r requirements.txt
```

## 🚀 Running the App

```bash
python server.py
```

Visit `http://localhost:5000` in your browser.

## 🧪 Development Notes

- Keep your `.env` file secret. It contains email credentials.
- Email sending is done via `smtplib` with secure login using environment variables.

## 📬 Contact Form

When a user submits the form on the contact page, their message is emailed directly to the owner using their Gmail account (credentials are stored securely in the `.env` file).

## 📄 License

MIT License
