from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# Configure the database file
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
# Configure folder to save uploaded photos
app.config['UPLOAD_FOLDER'] = 'static'
db = SQLAlchemy(app)

# Defining the structure of our inventory
class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, nullable=False)
    photo_path = db.Column(db.String(200))
    is_prize = db.Column(db.Boolean, default=False)

# Create the database file
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    items = Item.query.all()
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add_item():
    name = request.form.get('name')
    price = float(request.form.get('price'))
    category = request.form.get('category')
    is_prize = True if request.form.get('is_prize') else False
    
    # Save the photo
    photo = request.files.get('photo')
    photo_filename = ''
    if photo:
        photo_filename = photo.filename
        photo.save(os.path.join(app.config['UPLOAD_FOLDER'], photo_filename))
    
    new_item = Item(name=name, price=price, category=category, 
                    is_prize=is_prize, photo_path=photo_filename)
    db.session.add(new_item)
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
