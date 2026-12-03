const form = document.querySelector("#converter-form");
const valueInput = document.querySelector("#value");
const operationInput = document.querySelector("#operation");
const clearButton = document.querySelector("#clear-button");
const resultMessage = document.querySelector("#result-message");
const errorMessage = document.querySelector("#error-message");

const operationDetails = {
  C_TO_F: { from: "°C", to: "°F", decimalPlaces: 1 },
  F_TO_C: { from: "°F", to: "°C", decimalPlaces: 1 },
  KM_TO_MI: { from: "km", to: "mi", decimalPlaces: 2 },
  KG_TO_LB: { from: "kg", to: "lb", decimalPlaces: 2 },
};

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  resultMessage.textContent = "";
  errorMessage.textContent = "";

  const operation = operationInput.value;

  try {
    const response = await fetch("/api/convert", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        value: valueInput.value,
        operation,
      }),
    });
    const payload = await response.json();

    if (!response.ok) {
      errorMessage.textContent =
        typeof payload.detail === "string"
          ? payload.detail
          : "Unable to convert this value.";
      return;
    }

    const details = operationDetails[operation];
    const result = Number(payload.result).toFixed(details.decimalPlaces);
    resultMessage.textContent =
      `${payload.input_value} ${details.from} = ${result} ${details.to}`;
  } catch {
    errorMessage.textContent =
      "The conversion service could not be reached. Please try again.";
  }
});

clearButton.addEventListener("click", () => {
  form.reset();
  resultMessage.textContent = "";
  errorMessage.textContent = "";
});
