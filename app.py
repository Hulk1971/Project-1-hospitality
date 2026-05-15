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
            return '''
            <div style="font-family:sans-serif; text-align:center; margin-top:50px; padding:30px;">
                <div style="background:#d4edda; color:#155724; border:1px solid #c3e6cb; padding:20px; display:inline-block; border-radius:8px;">
                    <h2>🎉 Success!</h2>
                    <p>Paper feedback data stored securely on your MacBook.</p>
                    <hr style="border-top:1px solid #c3e6cb;">
                    <a href="/" style="background:#007bff; color:white; text-decoration:none; padding:10px 20px; border-radius:4px; display:inline-block; margin-top:10px;">Log Another Feedback Form</a>
                </div>
            </div>
            '''
        except Exception as e:
            return f'<div style="color:red; margin:50px;">Error storing data: {str(e)}</div>'
            
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Hospitality Feedback Portal</title>
    </head>
    <body style="background:#f8f9fa; font-family:sans-serif; padding:20px;">
        <div style="max-width: 450px; margin: 50px auto; background:white; border-radius:8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #e1e4e6; overflow:hidden;">
            <div style="background:#212529; color:white; text-align:center; padding:20px;">
                <h3 style="margin:0;">📋 Hospitality Feedback Entry</h3>
            </div>
            <div style="padding:25px;">
                <form method="POST">
                    <div style="margin-bottom:15px;">
                        <label style="display:block; margin-bottom:5px; font-weight:bold; color:#495057;">Customer Full Name</label>
                        <input type="text" name="name" placeholder="John Doe" required style="width:95%; padding:10px; border:1px solid #ced4da; border-radius:4px;">
                    </div>
                    <div style="margin-bottom:15px;">
                        <label style="display:block; margin-bottom:5px; font-weight:bold; color:#495057;">Phone Number</label>
                        <input type="tel" name="phone" placeholder="07123 456789" required style="width:95%; padding:10px; border:1px solid #ced4da; border-radius:4px;">
                    </div>
                    <div style="margin-bottom:15px;">
                        <label style="display:block; margin-bottom:5px; font-weight:bold; color:#495057;">Postal Address</label>
                        <textarea name="address" rows="2" placeholder="Street name, City" style="width:95%; padding:10px; border:1px solid #ced4da; border-radius:4px; font-family:sans-serif;"></textarea>
                    </div>
                    <div style="margin-bottom:15px;">
                        <label style="display:block; margin-bottom:5px; font-weight:bold; color:#495057;">Date of Birth</label>
                        <input type="date" name="dob" required style="width:95%; padding:10px; border:1px solid #ced4da; border-radius:4px;">
                    </div>
                    <div style="margin-bottom:20px;">
                        <label style="display:block; margin-bottom:5px; font-weight:bold; color:#495057;">Anniversary Date (Optional)</label>
                        <input type="date" name="anniversary" style="width:95%; padding:10px; border:1px solid #ced4da; border-radius:4px;">
                    </div>
                    <button type="submit" style="width:100%; background:#212529; color:white; border:none; padding:12px; border-radius:4px; font-size:16px; font-weight:bold; cursor:pointer;">Save Paper Feedback</button>
                </form>
            </div>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5001)
