POST /api/predict/questionnaire
- Request JSON:
  {
    "age": 72,
    "gender": "M",
    "q1": 2, "q2": 1, "q3": 0, "q4": 2, "q5": 1
  }
- Response JSON:
  {
    "predicted_level": 3,
    "probabilities": [ ... ]
  }

GET /api/questionnaire/definition
- returns questionnaire definition and note.
