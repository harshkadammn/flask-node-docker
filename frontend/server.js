const express = require("express");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3000;
const FLASK_URL = process.env.FLASK_URL || "http://backend:5000";

app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

app.post("/submit", async (req, res) => {
  try {
    // Forward the browser's form data to the Flask service.
    const flaskResponse = await fetch(`${FLASK_URL}/process`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(req.body)
    });

    const data = await flaskResponse.json();
    return res.status(flaskResponse.status).json(data);
  } catch (error) {
    console.error("Could not reach Flask backend:", error.message);
    return res.status(502).json({
      error: "The Flask backend is unavailable. Please try again."
    });
  }
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Express frontend running on port ${PORT}`);
  console.log(`Flask backend URL: ${FLASK_URL}`);
});
