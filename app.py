import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contacts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=True)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    contacts = Contact.query.all()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        if name and phone:
            new_contact = Contact(name=name, phone=phone, email=email if email else None)
            db.session.add(new_contact)
            db.session.commit()
            return redirect(url_for('index'))
        else:
            return render_template('form.html', action='add', error='نام و شماره تلفن نمی‌توانند خالی باشند')
    return render_template('form.html', action='add')

@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        if name and phone:
            contact.name = name
            contact.phone = phone
            contact.email = email if email else None
            db.session.commit()
            return redirect(url_for('index'))
        else:
            return render_template('form.html', action='edit', contact=contact, contact_id=contact_id, error='نام و شماره تلفن نمی‌توانند خالی باشند')
    return render_template('form.html', action='edit', contact=contact, contact_id=contact_id)

@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    db.session.delete(contact)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=False)
