from flask import Flask, render_template, request, redirect, session
from db_manager import Database
import api

app  = Flask(__name__)

app.secret_key = "12345"   # You can change it to any random string

dbo = Database()

@app.route('/')
def index():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration', methods=['post']) #helps to transfer the data( user-credentials) from user screen to server-side.
def perform_registration():
    name = request.form.get('user_ka_name')
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')
    response = dbo.insert_(name,email,password)
    if response:
        return render_template('login.html', message="Registration Successful. Please login to continue.")
    else:
        return render_template('register.html', message="Email Already Exists.")
    
@app.route('/perform_login', methods=['post'])
def  perform_login():
    email = request.form.get('user_wala_email')
    password = request.form.get('user_wala_password')

    response = dbo.search_(email,password)
    if response==1:
        session['logged_in']=1
        return redirect('/profile')
    elif response==-1:
         return render_template('login.html',message2='Password is incorrect')
    else:
        return render_template('login.html', message2="User does not exists.")


@app.route('/profile')
def profile():
        if session.get('logged_in') == 1:
            return render_template('profile.html')
        else:
             return redirect('/')
    

@app.route('/ner')
def ner():
        if session.get('logged_in')==1:
             return render_template('ner.html')
        else:
             return redirect('/')
   

@app.route('/perform_ner', methods=['post'])
def perform_ner():
        if session.get('logged_in')==1:
            text= request.form.get('ner_wala_text')
            return "text mil gaya"
        else:
             return redirect('/')



@app.route('/semantic')
def semantic():
        if session.get('logged_in')==1:
            return render_template('semantic_analysis.html')
        else:
             return redirect('/')
    


@app.route('/perform_semantic', methods=['post'])
def perform_semantic():
        if session.get('logged_in')==1:
            text = request.form.get('semantic_wala_text')
            response = api.perform_sentiment_analysis(text)
            return render_template('semantic_analysis.html', response=response)
        else:
             return redirect('/')
    
        
    
  


    
if __name__ == "__main__":
    app.run(debug=True)
