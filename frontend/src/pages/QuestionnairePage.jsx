// frontend/src/pages/QuestionnairePage.jsx
import React, { useState } from "react";
import api from "../api/apiClient";
import QuestionnaireForm from "../components/QuestionnaireForm";

export default function QuestionnairePage() {
  const [form, setForm] = useState({ age: 70, gender: "M", q1:0,q2:0,q3:0,q4:0,q5:0 });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const submit = async () => {
    setLoading(true);
    try {
      const res = await api.post("/api/predict/questionnaire", form);
      setResult(res.data);
    } catch (err) {
      alert("Prediction failed: " + (err.response?.data?.detail || err.message));
    } finally { setLoading(false); }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Questionnaire</h2>
      <QuestionnaireForm form={form} setForm={setForm} />
      <button onClick={submit} disabled={loading}>{loading ? "Working..." : "Submit"}</button>
      {result && (
  <div style={{ marginTop: 20 }}>
          <h3>Result</h3>
          <p><strong>Predicted Level: {result.predicted_level}</strong></p>
          <p>{result.explanation}</p>
          <pre>{JSON.stringify(result.probabilities, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
