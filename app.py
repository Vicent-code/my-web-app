from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    # Everything inside this function is indented 4 spaces
    return '''
    <html>
        <head><title>Graduate Trainee Assessment</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 100px;">
            <h1 style="color: blue;">Deployment Successful</h1>
            <p>The application is running on <b>Port 8080</b>.</p>
            <hr>
            <p>Developed by: Ssenfuma Vicent Kenneth</p>
        </body>
    </html>
    '''

# This part must be at the very start of the line (no spaces)
if __name__ == '__main__':
    # Only this line is indented inside the 'if' block
    app.run(host='0.0.0.0', port=8080)