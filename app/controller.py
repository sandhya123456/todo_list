from flask import render_template,url_for,session,flash,redirect
from config.database import get_db
from app import app

@app.route('/',methods=['GET'])
def index():
    return render_template("index.html")


@app.route('/admin')
def admin_page():
    return render_template("admin_dashboard.html")    