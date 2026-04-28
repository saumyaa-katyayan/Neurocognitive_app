// frontend/src/api/apiClient.js
import axios from "axios";

const API_BASE = process.env.REACT_APP_API_BASE || "http://127.0.0.1:8000";

export default axios.create({
  baseURL: API_BASE,
  timeout: 5000,
});
