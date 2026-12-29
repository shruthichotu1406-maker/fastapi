
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FastAPI Project</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #d9a7c7, #fffcdc);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
            }

            .container {
                background: white;
                padding: 40px;
                border-radius: 18px;
                text-align: center;
                box-shadow: 0 10px 30px rgba(0,0,0,0.15);
            }

            h1 {
                color: #6a11cb;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Welcome to FastAPI!</h1>
            <p>Your application is running successfully.</p>
        </div>
    </body>
    </html>
    """
