let expression = "";

function press(value) {
  expression += value;
  document.getElementById("display").value = expression;
}

function calculate() {
  try {
    const result = eval(expression);
    document.getElementById("display").value = result;
    expression = result.toString();
  } catch (e) {
    document.getElementById("display").value = "Error";
    expression = "";
  }
}

function clearDisplay() {
  expression = "";
  document.getElementById("display").value = "";
}