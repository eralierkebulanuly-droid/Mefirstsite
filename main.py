from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>Arsen Calc</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            background: linear-gradient(145deg, #0a0a0f 0%, #0f0f15 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: 'Segoe UI', 'Inter', system-ui, -apple-system, sans-serif;
            padding: 20px;
        }

        .calculator {
            background: rgba(20, 20, 30, 0.8);
            backdrop-filter: blur(20px);
            border-radius: 48px;
            padding: 24px;
            box-shadow: 0 25px 45px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            width: 100%;
            max-width: 380px;
        }

        .display {
            background: #050508;
            border-radius: 32px;
            padding: 28px 20px;
            margin-bottom: 24px;
            text-align: right;
            border: 1px solid rgba(255, 255, 255, 0.05);
            box-shadow: inset 0 4px 8px rgba(0, 0, 0, 0.3);
        }

        .display input {
            background: transparent;
            border: none;
            color: #f0f0f5;
            font-size: 48px;
            font-weight: 500;
            text-align: right;
            width: 100%;
            outline: none;
            font-family: 'Segoe UI', monospace;
            letter-spacing: 1px;
        }

        .result-area {
            font-size: 18px;
            color: #7c6af7;
            margin-top: 8px;
            font-weight: 500;
            min-height: 28px;
        }

        .buttons {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
        }

        button {
            background: rgba(30, 30, 40, 0.9);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 28px;
            padding: 20px 0;
            font-size: 24px;
            font-weight: 600;
            color: #f0f0f5;
            cursor: pointer;
            transition: all 0.2s ease;
            backdrop-filter: blur(10px);
            font-family: 'Segoe UI', monospace;
        }

        button:active {
            transform: scale(0.94);
            background: #7c6af7;
            border-color: #7c6af7;
        }

        .operator {
            background: linear-gradient(135deg, #7c6af7, #5a4ee8);
            color: white;
            font-size: 28px;
            font-weight: 700;
        }

        .equals {
            background: linear-gradient(135deg, #f7706a, #e85a4e);
            color: white;
            font-weight: 800;
        }

        .clear {
            background: rgba(247, 112, 106, 0.25);
            color: #f7706a;
            border-color: rgba(247, 112, 106, 0.3);
        }

        @media (max-width: 480px) {
            .calculator {
                padding: 16px;
            }
            button {
                padding: 16px 0;
                font-size: 20px;
            }
            .display input {
                font-size: 36px;
            }
        }
    </style>
</head>
<body>
    <div class="calculator">
        <div class="display">
            <input type="text" id="display" readonly value="0">
            <div class="result-area" id="resultArea"></div>
        </div>
        <div class="buttons">
            <button class="clear" onclick="clearDisplay()">AC</button>
            <button class="operator" onclick="appendOperation('(')">(</button>
            <button class="operator" onclick="appendOperation(')')">)</button>
            <button class="operator" onclick="appendOperation('/')">÷</button>

            <button onclick="appendNumber('7')">7</button>
            <button onclick="appendNumber('8')">8</button>
            <button onclick="appendNumber('9')">9</button>
            <button class="operator" onclick="appendOperation('*')">×</button>

            <button onclick="appendNumber('4')">4</button>
            <button onclick="appendNumber('5')">5</button>
            <button onclick="appendNumber('6')">6</button>
            <button class="operator" onclick="appendOperation('-')">−</button>

            <button onclick="appendNumber('1')">1</button>
            <button onclick="appendNumber('2')">2</button>
            <button onclick="appendNumber('3')">3</button>
            <button class="operator" onclick="appendOperation('+')">+</button>

            <button onclick="appendNumber('0')">0</button>
            <button onclick="appendNumber('.')">.</button>
            <button onclick="backspace()">⌫</button>
            <button class="equals" onclick="calculateResult()">=</button>
        </div>
    </div>

    <script>
        let display = document.getElementById('display');
        let resultArea = document.getElementById('resultArea');
        let currentExpression = '';
        let lastResult = null;
        let overwriteMode = false;

        function updateDisplay(value) {
            display.value = value;
        }

        function appendNumber(num) {
            if (overwriteMode) {
                currentExpression = '';
                overwriteMode = false;
            }
            if (currentExpression === '0' && num !== '.') {
                currentExpression = num;
            } else {
                currentExpression += num;
            }
            updateDisplay(currentExpression);
        }

        function appendOperation(op) {
            if (overwriteMode) {
                overwriteMode = false;
            }
            let lastChar = currentExpression.slice(-1);
            if (['+', '-', '*', '/', '(', ')'].includes(lastChar) && ['+', '-', '*', '/', '(', ')'].includes(op)) {
                currentExpression = currentExpression.slice(0, -1) + op;
            } else {
                currentExpression += op;
            }
            updateDisplay(currentExpression);
        }

        function clearDisplay() {
            currentExpression = '';
            updateDisplay('0');
            resultArea.innerText = '';
            overwriteMode = false;
        }

        function backspace() {
            if (overwriteMode) {
                clearDisplay();
                return;
            }
            currentExpression = currentExpression.slice(0, -1);
            if (currentExpression === '') {
                updateDisplay('0');
            } else {
                updateDisplay(currentExpression);
            }
        }

        function calculateResult() {
            if (!currentExpression) return;
            let expr = currentExpression.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-');
            try {
                let result = eval(expr);
                if (isNaN(result) || !isFinite(result)) throw new Error('Invalid');
                result = Math.round(result * 100000000) / 100000000;
                let resultStr = String(result);
                resultArea.innerText = '= ' + resultStr;
                currentExpression = resultStr;
                updateDisplay(resultStr);
                overwriteMode = true;
            } catch (e) {
                resultArea.innerText = 'Ошибка';
                setTimeout(() => {
                    resultArea.innerText = '';
                }, 1200);
            }
        }

        document.addEventListener('keydown', function(event) {
            const key = event.key;
            if (!isNaN(key) || key === '.') {
                appendNumber(key);
            } else if (key === '+' || key === '-' || key === '*' || key === '/' || key === '(' || key === ')') {
                appendOperation(key);
            } else if (key === 'Enter') {
                calculateResult();
            } else if (key === 'Backspace') {
                backspace();
            } else if (key === 'Escape') {
                clearDisplay();
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
