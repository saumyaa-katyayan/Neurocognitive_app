// frontend/src/components/QuestionnaireForm.jsx
import React, { useEffect, useState } from "react";
import api from "../api/apiClient";

export default function QuestionnaireForm({ form, setForm }) {
  const [questions, setQuestions] = useState({});

  useEffect(() => {
    async function loadQ() {
      const res = await api.get("/api/questionnaire/definition");
      setQuestions(res.data.questions);
    }
    loadQ();
  }, []);

  const handleChange = (key, value) => {
    setForm(prev => ({ ...prev, [key]: value }));
  };

  return (
    <div style={{ marginBottom: 20 }}>
      <div>
        <label><strong>Age</strong></label><br />
        <input type="number" value={form.age} onChange={e=>handleChange("age", +e.target.value)} />
      </div>

      <div style={{ marginTop: 10 }}>
        <label><strong>Gender</strong></label><br />
        <select value={form.gender} onChange={e=>handleChange("gender", e.target.value)}>
          <option value="M">Male</option>
          <option value="F">Female</option>
        </select>
      </div>

      <hr />

      {Object.keys(questions).map(qKey => (
        <div key={qKey} style={{ marginTop: 15 }}>
          <label><strong>{questions[qKey]}</strong></label>
          <br />
          <select value={form[qKey]}
            onChange={e=>handleChange(qKey, +e.target.value)}>

            <option value={0}>0 - No issues</option>
            <option value={1}>1 - Minor issues</option>
            <option value={2}>2 - Moderate issues</option>
            <option value={3}>3 - Frequent issues</option>
            <option value={4}>4 - Severe issues</option>

          </select>
        </div>
      ))}
    </div>
  );
}
