import webbrowser
import os

def create_and_open_webpage():
    # We are writing HTML, CSS, and JavaScript all in one file
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Password Checker & Generator</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #1e1e1e;
                color: #ffffff;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }
            .container {
                background-color: #2d2d2d;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
                width: 450px;
                text-align: center;
            }
            h1 { color: #4CAF50; margin-bottom: 20px; font-size: 24px;}
            h2 { color: #bbbbbb; margin-bottom: 15px; font-size: 18px; text-align: left; border-bottom: 1px solid #444; padding-bottom: 5px;}
            
            /* Input styling */
            input[type="text"] {
                width: 100%;
                padding: 12px;
                margin: 10px 0;
                box-sizing: border-box;
                border: 2px solid #444;
                border-radius: 5px;
                background-color: #1e1e1e;
                color: white;
                font-size: 16px;
            }
            button {
                background-color: #4CAF50;
                color: white;
                padding: 12px 20px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                width: 100%;
                margin-top: 10px;
                font-weight: bold;
            }
            button:hover { background-color: #45a049; }
            
            /* Generator Options */
            .options {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 10px;
                text-align: left;
                margin-bottom: 15px;
                font-size: 14px;
            }
            .options label { cursor: pointer; }
            input[type="number"] {
                width: 60px;
                padding: 5px;
                background-color: #1e1e1e;
                color: white;
                border: 1px solid #444;
                border-radius: 4px;
            }

            /* Result Display */
            #result { margin-top: 20px; font-size: 18px; font-weight: bold; }
            .weak { color: #ff4d4d; }
            .moderate { color: #ffa64d; }
            .strong { color: #4CAF50; }
            .tips { text-align: left; margin-top: 10px; font-size: 14px; color: #bbbbbb; }
            
            /* Generated Password Box */
            .generated-box {
                background-color: #1e1e1e;
                border: 2px dashed #4CAF50;
                padding: 15px;
                margin-top: 20px;
                border-radius: 5px;
                font-size: 20px;
                font-family: monospace;
                letter-spacing: 2px;
                display: none; /* Hidden until generated */
                word-break: break-all;
            }
        </style>
    </head>
    <body>

    <div class="container">
        
        <!-- SECTION 1: CHECKER -->
        <h1>🔒 Password Checker</h1>
        <p>Type a password to see how strong it is:</p>
        <input type="text" id="passwordInput" placeholder="Enter password here..." oninput="checkPassword()">
        
        <div id="result"></div>
        <div id="tips" class="tips"></div>

        <br><hr style="border-color: #444;"><br>

        <!-- SECTION 2: GENERATOR -->
        <h2>✨ Need a strong password?</h2>
        <p style="font-size: 14px; color: #bbbbbb;">Choose your requirements:</p>
        
        <div style="margin-bottom: 15px;">
            Length: <input type="number" id="genLength" value="12" min="4" max="50">
        </div>

        <div class="options">
            <label><input type="checkbox" id="chkUpper" checked> Uppercase (A-Z)</label>
            <label><input type="checkbox" id="chkLower" checked> Lowercase (a-z)</label>
            <label><input type="checkbox" id="chkNumber" checked> Numbers (0-9)</label>
            <label><input type="checkbox" id="chkSymbol" checked> Symbols (!@#$)</label>
        </div>

        <button onclick="generatePassword()">Generate Password</button>

        <div id="generatedBox" class="generated-box"></div>

    </div>

    <script>
        // --- CHECKER LOGIC ---
        function checkPassword() {
            let password = document.getElementById('passwordInput').value;
            let score = 0;
            let tips = [];

            if (password.length === 0) {
                document.getElementById('result').innerHTML = "";
                document.getElementById('tips').innerHTML = "";
                return;
            }

            if (password.length >= 12) { score += 2; } 
            else if (password.length >= 8) { score += 1; } 
            else { tips.push("Make it longer (at least 8 characters)."); }

            if (/[a-z]/.test(password)) { score += 1; } else { tips.push("Add lowercase letters."); }
            if (/[A-Z]/.test(password)) { score += 1; } else { tips.push("Add uppercase letters."); }
            if (/[0-9]/.test(password)) { score += 1; } else { tips.push("Add numbers."); }
            if (/[^A-Za-z0-9]/.test(password)) { score += 1; } else { tips.push("Add special symbols (e.g., !, @, #)."); }

            let resultDiv = document.getElementById('result');
            let tipsDiv = document.getElementById('tips');
            
            resultDiv.innerHTML = "Score: " + score + " / 6<br>";
            
            if (score >= 6) {
                resultDiv.innerHTML += "<span class='strong'>🟢 VERY STRONG</span>";
                tipsDiv.innerHTML = "Great job! This is a secure password.";
            } else if (score >= 4) {
                resultDiv.innerHTML += "<span class='moderate'>🟡 MODERATE</span>";
                tipsDiv.innerHTML = "<b>To make it stronger:</b><br>- " + tips.join("<br>- ");
            } else {
                resultDiv.innerHTML += "<span class='weak'>🔴 WEAK</span>";
                tipsDiv.innerHTML = "<b>To make it stronger:</b><br>- " + tips.join("<br>- ");
            }
        }

        // --- GENERATOR LOGIC ---
        function generatePassword() {
            let length = document.getElementById('genLength').value;
            let useUpper = document.getElementById('chkUpper').checked;
            let useLower = document.getElementById('chkLower').checked;
            let useNumber = document.getElementById('chkNumber').checked;
            let useSymbol = document.getElementById('chkSymbol').checked;

            let upperChars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
            let lowerChars = "abcdefghijklmnopqrstuvwxyz";
            let numberChars = "0123456789";
            let symbolChars = "!@#$%^&*()_+~`|}{[]:;?><,./-=";

            let allChars = "";
            let generatedPass = "";

            // Ensure at least one of each selected type is included
            if (useUpper) { allChars += upperChars; }
            if (useLower) { allChars += lowerChars; }
            if (useNumber) { allChars += numberChars; }
            if (useSymbol) { allChars += symbolChars; }

            if (allChars.length === 0) {
                alert("Please select at least one character type!");
                return;
            }

            // Generate the password
            for (let i = 0; i < length; i++) {
                let randomIndex = Math.floor(Math.random() * allChars.length);
                generatedPass += allChars[randomIndex];
            }

            // Display it
            let box = document.getElementById('generatedBox');
            box.style.display = "block";
            box.innerHTML = generatedPass;
            
            // Auto-fill the checker with the new password so they can see it's strong
            document.getElementById('passwordInput').value = generatedPass;
            checkPassword(); 
        }
    </script>

    </body>
    </html>
    """

    # Save to file
    file_name = "password_tool_v2.html"
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(html_content)

    # Get path and open in browser
    file_path = os.path.abspath(file_name)
    print("Opening the Advanced Password Tool in your browser...")
    webbrowser.open(f"file://{file_path}")

if __name__ == "__main__":
    create_and_open_webpage()