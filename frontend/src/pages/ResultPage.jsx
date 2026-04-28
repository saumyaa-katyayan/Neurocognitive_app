// frontend/src/pages/ResultPage.jsx
import React from "react";
export default function ResultPage({ result }) {
  if (!result) return <div>No result</div>;
  return (
    <div>
      <h2>Prediction</h2>
      <p>Predicted Level: <strong>{result.predicted_level}</strong></p>
      <pre>{JSON.stringify(result.probabilities, null, 2)}</pre>
    </div>
  );
}
