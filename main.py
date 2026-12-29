
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #d9a7c7, #fffcdc);
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 25px;
}

.container {
    width: 100%;
    max-width: 550px;
    background: white;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    overflow: hidden;
}

.header {
    background: linear-gradient(135deg, #6a11cb, #2575fc);
    color: white;
    text-align: center;
    padding: 30px 20px;
}

.header h1 {
    font-size: 27px;
    margin-bottom: 10px;
}

.header p {
    font-size: 14px;
}

.form-container {
    padding: 30px;
}

.form-container h2 {
    text-align: center;
    margin-bottom: 25px;
    color: #333;
}

.input-group {
    margin-bottom: 18px;
}

label {
    display: block;
    margin-bottom: 8px;
    font-weight: bold;
    color: #444;
}

input {
    width: 100%;
    padding: 13px;
    border: 1px solid #ccc;
    border-radius: 8px;
    font-size: 15px;
    outline: none;
}

input:focus {
    border-color: #6a11cb;
    box-shadow: 0 0 5px rgba(106,17,203,0.2);
}

button {
    width: 100%;
    padding: 15px;
    background: linear-gradient(135deg, #6a11cb, #2575fc);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 17px;
    font-weight: bold;
    cursor: pointer;
    margin-top: 10px;
}

button:hover {
    opacity: 0.9;
}

.result {
    margin-top: 25px;
    padding: 20px;
    background: #e8f5e9;
    border-left: 5px solid #2e7d32;
    border-radius: 8px;
    text-align: center;
}

.result h3 {
    color: #2e7d32;
    margin-bottom: 10px;
}

.result p {
    font-size: 22px;
    font-weight: bold;
    color: #333;
}

footer {
    text-align: center;
    padding: 15px;
    color: #777;
    font-size: 12px;
}
