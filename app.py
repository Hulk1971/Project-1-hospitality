import os
import io
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, Response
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
                    <a href="/manager" style="background:#6c757d; color:white; text-decoration:none; padding:10px 20px; border-radius:4px; display:inline-block; margin-top:10px; margin-left:10px;">View Manager Dashboard</a>
                </div>
            </div>
            '''
        except Exception as e:
            return f'<div style="color:red; margin:50px;">Error storing data: {str(e)}</div>'
            
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>Hospitality Feedback Portal</title></head>
    <body style="background:#f8f9fa; font-family:sans-serif; padding:20px;">
        <div style="max-width: 450px; margin: 50px auto; background:white; border-radius:8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #e1e4e6; overflow:hidden;">
            <div style="background:#212529; color:white; text-align:center; padding:20px;"><h3 style="margin:0;">📋 Hospitality Feedback Entry</h3></div>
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
                <div style="text-align:center; margin-top:15px;"><a href="/manager" style="color:#6c757d; font-size:14px;">Go to Manager Dashboard</a></div>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/manager', methods=['GET', 'POST'])
def manager_dashboard():
    authenticated = False
    error_msg = ""
    
    if request.method == 'POST' and 'passcode' in request.form:
        if request.form.get('passcode') == "Jayesh2026":
            authenticated = True
        else:
            error_msg = "❌ Invalid Passcode. Access Denied."
            
    # Keep the user logged in during file actions
    if request.args.get('auth') == 'true' or authenticated:
        customers = Customer.query.order_by(Customer.name).all()
        table_rows = ""
        for c in customers:
            table_rows += f'''
            <tr>
                <td style="padding:12px; border-bottom:1px solid #dee2e6;">{c.name}</td>
                <td style="padding:12px; border-bottom:1px solid #dee2e6;">{c.phone}</td>
                <td style="padding:12px; border-bottom:1px solid #dee2e6;">{c.address or 'N/A'}</td>
                <td style="padding:12px; border-bottom:1px solid #dee2e6;">{c.dob.strftime('%d %b %Y')}</td>
                <td style="padding:12px; border-bottom:1px solid #dee2e6;">{c.anniversary.strftime('%d %b %Y') if c.anniversary else 'N/A'}</td>
                <td style="padding:12px; border-bottom:1px solid #dee2e6; text-align:center;">
                    <a href="/delete/{c.id}" onclick="return confirm('Are you sure you want to delete this customer record?');" style="background:#dc3545; color:white; text-decoration:none; padding:5px 10px; border-radius:4px; font-size:12px; font-weight:bold;">Delete</a>
                </td>
            </tr>
            '''
            
        return f'''
        <div style="font-family:sans-serif; max-width:1000px; margin:40px auto; padding:20px; background:white; border-radius:8px; box-shadow:0 4px 6px rgba(0,0,0,0.1); border:1px solid #e1e4e6;">
            <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #212529; padding-bottom:15px; margin-bottom:20px;">
                <h2 style="margin:0; color:#212529;">🔐 Secure Manager Dashboard</h2>
                <div>
                    <a href="/export" style="background:#28a745; color:white; text-decoration:none; padding:8px 15px; border-radius:4px; font-weight:bold; font-size:14px; margin-right:10px;">📥 Export Excel</a>
                    <a href="/" style="background:#007bff; color:white; text-decoration:none; padding:8px 15px; border-radius:4px; font-weight:bold; font-size:14px;">+ Add New Entry</a>
                </div>
            </div>
            
            <!-- Excel Import Tool Block -->
            <div style="background:#f8f9fa; padding:15px; border-radius:6px; border:1px solid #dee2e6; margin-bottom:20px;">
                <h4 style="margin:0 0 10px 0;">📤 Bulk Import Spreadsheet Rows</h4>
                <form action="/import" method="POST" enctype="multipart/form-data" style="display:flex; align-items:center; gap:10px;">
                    <input type="file" name="excel_file" accept=".xlsx, .xls" required style="font-size:14px;">
                    <button type="submit" style="background:#17a2b8; color:white; border:none; padding:6px 12px; border-radius:4px; font-weight:bold; cursor:pointer; font-size:14px;">Upload & Parse</button>
                </form>
            </div>

            <table style="width:100%; border-collapse:collapse; text-align:left;">
                <thead>
                    <tr style="background:#212529; color:white;">
                        <th style="padding:12px;">Name</th>
                        <th style="padding:12px;">Phone Number</th>
                        <th style="padding:12px;">Address</th>
                        <th style="padding:12px;">Date of Birth</th>
                        <th style="padding:12px;">Anniversary</th>
                        <th style="padding:12px; text-align:center;">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows or '<tr><td colspan="6" style="padding:20px; text-align:center; color:#6c757d;">No customer data records found.</td></tr>'}
                </tbody>
            </table>
        </div>
        '''

    return f'''
    <div style="font-family:sans-serif; max-width:350px; margin:100px auto; padding:30px; background:white; border-radius:8px; box-shadow:0 4px 6px rgba(0,0,0,0.1); border:1px solid #e1e4e6; text-align:center;">
        <h2 style="margin-bottom:10px; color:#212529;">🔑 Verification Required</h2>
        <p style="color:#6c757d; font-size:14px; margin-bottom:20px;">Enter manager credentials to unlock the feedback database file.</p>
        {"<p style='color:red; font-size:14px; font-weight:bold;'>" + error_msg + "</p>" if error_msg else ""}
        <form method="POST">
            <input type="password" name="passcode" placeholder="Enter Admin Passcode" required style="width:90%; padding:12px; margin-bottom:20px; border:1px solid #ced4da; border-radius:4px; font-size:16px; text-align:center;">
            <button type="submit" style="width:97%; background:#212529; color:white; border:none; padding:12px; border-radius:4px; font-size:16px; font-weight:bold; cursor:pointer;">Unlock System</button>
        </form>
    </div>
    '''

@app.route('/delete/<int:customer_id>')
def delete_customer(customer_id):
    customer = Customer.query.get_or_400(customer_id)
    db.session.delete(customer)
    db.session.commit()
    return redirect(url_for('manager_dashboard', auth='true'))

@app.route('/export')
def export_excel():
    customers = Customer.query.all()
    data = []
    for c in customers:
        data.append({
            "Name": c.name,
            "Phone": c.phone,
            "Address": c.address,
            "Date of Birth": c.dob.strftime('%Y-%m-%d'),
            "Anniversary": c.anniversary.strftime('%Y-%m-%d') if c.anniversary else ''
        })
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Customer Records')
    output.seek(0)
    
    return Response(
        output.getvalue(),
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-disposition": "attachment; filename=hospitality_customers.xlsx"}
    )

@app.route('/import', methods=['POST'])
def import_excel():
    if 'excel_file' not in request.files:
        return redirect(url_for('manager_dashboard', auth='true'))
    file = request.files['excel_file']
    if file.filename == '':
        return redirect(url_for('manager_dashboard', auth='true'))
        
    try:
        df = pd.read_excel(file)
        # Process and map Excel headings cleanly to our SQLite columns
        for _, row in df.iterrows():
            dob_val = pd.to_datetime(row['Date of Birth']).date()
            anni_val = row.get('Anniversary')
            anni_parsed = pd.to_datetime(anni_val).date() if pd.notna(anni_val) and str(anni_val).strip() != '' else None
            
            new_cust = Customer(
                name=str(row['Name']),
                phone=str(row['Phone']),
                address=str(row['Address']) if pd.notna(row['Address']) else None,
                dob=dob_val,
                anniversary=anni_parsed
            )
            db.session.add(new_cust)
        db.session.commit()
    except Exception as e:
        return f'<div style="font-family:sans-serif; margin:50px; color:red;"><h3>Parsing Error</h3><p>{str(e)}</p><br><a href="/manager?auth=true">Back to Dashboard</a></div>'
        
    return redirect(url_for('manager_dashboard', auth='true'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
