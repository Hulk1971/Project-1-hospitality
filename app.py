import os
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=True)
    dob = db.Column(db.Date, nullable=False)
    anniversary = db.Column(db.Date, nullable=True)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            dob_parsed = datetime.strptime(request.form['dob'], '%Y-%m-%d').date()
            anni_form = request.form.get('anniversary')
            anni_parsed = datetime.strptime(anni_form, '%Y-%m-%d').date() if anni_form else None
            
            new_customer = Customer(
                name=request.form['name'],
                phone=request.form['phone'],
                address=request.form['address'],
                dob=dob_parsed,
                anniversary=anni_parsed
            )
            db.session.add(new_customer)
            db.session.commit()
            return '<h1>Success! Data stored safely.</h1><br><a href="/">Go Back</a>'
        except Exception as e:
            return f"Error storing data: {str(e)}"
            
    return '''
    <div style="font-family:sans-serif; max-width:400px; margin:40px auto; padding:20px; border:1px solid #ccc; border-radius:8px;">
        <h2 style="text-align:center; color:#333;">Hospitality Feedback Form</h2>
        <form method="POST">
            <label>Customer Name:</label><br><input type="text" name="name" required style="width:100%; margin-bottom:15px; padding:8px;"><br>
            <label>Phone Number:</label><br><input type="text" name="phone" required style="width:100%; margin-bottom:15px; padding:8px;"><br>
            <label>Address:</label><br><textarea name="address" style="width:100%; margin-bottom:15px; padding:8px; height:60px;"></textarea><br>
            <label>Date of Birth:</label><br><input type="date" name="dob" required style="width:100%; margin-bottom:15px; padding:8px;"><br>
            <label>Anniversary (Optional):</label><br><input type="date" name="anniversary" style="width:100%; margin-bottom:20px; padding:8px;"><br>
            <input type="submit" value="Save Paper Feedback" style="width:100%; padding:10px; background:#007bff; color:white; border:none; border-radius:4px; font-size:16px; cursor:pointer;">
        </form>
    </div>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5001)

