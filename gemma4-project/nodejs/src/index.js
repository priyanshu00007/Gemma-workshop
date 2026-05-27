require("dotenv").config();

const express = require("express");
const app = express();

// import the Genkit and Google AI plugin libraries
const { googleAI } = require("@genkit-ai/googleai");
const { genkit } = require("genkit");

// configure a Genkit instance
const ai = genkit({
  plugins: [googleAI({ apiKey: process.env.GEMINI_API_KEY })],
  model: googleAI.model("gemini-2.5-flash"),
});

const PORT = 3002;

app.get("/", async (req, res) => {
});

app.listen(PORT, () => console.log("Backend is Running"));
