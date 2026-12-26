import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import { Toaster } from "react-hot-toast";
import App from "./App";
import "./index.css";
import "./fonts.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
      <Toaster
        position="top-center"
        toastOptions={{
          duration: 3500,
          style: {
            direction: "rtl",
            borderRadius: "16px",
            background: "rgba(255,255,255,.82)",
            color: "#172033",
            border: "1px solid rgba(255,255,255,.7)",
            backdropFilter: "blur(18px)",
          },
        }}
      />
    </BrowserRouter>
  </React.StrictMode>,
);
