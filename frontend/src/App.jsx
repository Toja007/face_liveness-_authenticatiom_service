import { useEffect, useRef, useState } from "react";
import Webcam from "react-webcam";

function App() {
  const webcamRef = useRef(null);

  const [userId, setUserId] = useState("");

  const [cameraOpen, setCameraOpen] = useState(false);

  const [mode, setMode] = useState(null); // register | authenticate

  const [status, setStatus] = useState(
    "Look at the camera"
  );

  const [busy, setBusy] = useState(false);

  const [completed, setCompleted] = useState(false);

  // NEW
  const MAX_ATTEMPTS = 5;

  const [attemptsLeft, setAttemptsLeft] =
    useState(MAX_ATTEMPTS);

  const [locked, setLocked] = useState(false);

  const [countdown, setCountdown] = useState(20);

  async function sendImage(endpoint) {

    if (busy) return;

    if (locked) return;

    if (!webcamRef.current) return;

    const image =
      webcamRef.current.getScreenshot();

    if (!image) return;

    setBusy(true);

    try {

      const blob = await fetch(image)
        .then((res) => res.blob());

      const formData = new FormData();

      formData.append("user_id", userId);

      formData.append(
        "selfie",
        blob,
        "selfie.jpg"
      );

      if (endpoint === "register") {

        setStatus("Registering...");

      } else {

        setStatus("Authenticating...");

      }

      const response = await fetch(

        `http://127.0.0.1:8000/${endpoint}`,

        {
          method: "POST",

          body: formData,
        }

      );

      const data = await response.json();

      console.log(data);

      if (response.ok) {

        if (endpoint === "register") {

          setStatus(
            "✅ Registration Successful"
          );

        } else {

          setStatus(
            "✅ Authentication Successful"
          );

        }

        setCompleted(true);

        setBusy(false);

        return;
      }

      // Backend rejected request

      const remaining =
        attemptsLeft - 1;

      setAttemptsLeft(remaining);

      setStatus(
        data.detail || "Authentication failed"
      );

      if (remaining <= 0) {

        setLocked(true);

        setCountdown(20);

      }

    } catch (err) {

      console.error(err);

      setStatus("Server unavailable");

    }

    setBusy(false);

  }

  // Automatic Capture

  useEffect(() => {

    if (!cameraOpen) return;

    if (completed) return;

    if (locked) return;

    const interval = setInterval(() => {

      if (mode === "register") {

        sendImage("register");

      }

      if (mode === "authenticate") {

        sendImage("authenticate");

      }

    }, 1000);

    return () => clearInterval(interval);

  }, [
    cameraOpen,
    completed,
    mode,
    busy,
    locked,
  ]);

  // Lock countdown

  useEffect(() => {

    if (!locked) return;

    const timer = setInterval(() => {

      setCountdown((value) => {

        if (value <= 1) {

          clearInterval(timer);

          setLocked(false);

          setAttemptsLeft(MAX_ATTEMPTS);

          setCountdown(20);

          setCameraOpen(false);

          setCompleted(false);

          setBusy(false);

          setMode(null);

          setUserId("");

          setStatus(
            "Look at the camera"
          );

          return 20;

        }

        return value - 1;

      });

    }, 1000);

    return () => clearInterval(timer);

  }, [locked]);

  // ==========================
  // HOME SCREEN
  // ==========================

  if (!cameraOpen) {
    return (
      <div
        style={{
          height: "100vh",
          background: "#111",
          color: "white",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          flexDirection: "column",
          gap: 20,
        }}
      >
        <h1>Face Authentication Demo</h1>

        <input
          placeholder="Enter User ID"
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          style={{
            padding: 12,
            width: 280,
            borderRadius: 10,
            border: "none",
            fontSize: 16,
          }}
        />

        <div
          style={{
            display: "flex",
            gap: 15,
          }}
        >
          <button
            onClick={() => {
              if (!userId.trim()) {
                alert("Enter a User ID");
                return;
              }

              setMode("register");
              setCameraOpen(true);
              setStatus("Look at the camera");
            }}
          >
            Register
          </button>

          <button
            onClick={() => {
              if (!userId.trim()) {
                alert("Enter a User ID");
                return;
              }

              setMode("authenticate");
              setCameraOpen(true);
              setStatus("Look at the camera");
            }}
          >
            Authenticate
          </button>
        </div>
      </div>
    );
  }

  // ==========================
  // LOCK SCREEN
  // ==========================

  if (locked) {
    return (
      <div
        style={{
          height: "100vh",
          background: "#111",
          color: "white",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          flexDirection: "column",
          textAlign: "center",
        }}
      >
        <h1>🔒 Too many failed attempts</h1>

        <h2>Try again in</h2>

        <h1
          style={{
            fontSize: 70,
          }}
        >
          {countdown}
        </h1>
      </div>
    );
  }

  // ==========================
  // SUCCESS SCREEN
  // ==========================

  if (completed) {
    return (
      <div
        style={{
          height: "100vh",
          background: "#111",
          color: "white",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          flexDirection: "column",
          gap: 20,
        }}
      >
        <h1>✅ Success</h1>

        <h2>{status}</h2>

        <button
          onClick={() => {
            setCompleted(false);
            setCameraOpen(false);
            setBusy(false);
            setAttemptsLeft(MAX_ATTEMPTS);
            setMode(null);
            setStatus("Look at the camera");
          }}
        >
          Back Home
        </button>
      </div>
    );
  }

  // ==========================
  // CAMERA SCREEN
  // ==========================

  return (
    <div
      style={{
        height: "100vh",
        background: "#111",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        flexDirection: "column",
        color: "white",
      }}
    >
      <Webcam
        ref={webcamRef}
        mirrored
        audio={false}
        screenshotFormat="image/jpeg"
        videoConstraints={{
          facingMode: "user",
        }}
        style={{
          width: 420,
          borderRadius: 20,
          marginBottom: 20,
        }}
      />

      <h2>{status}</h2>

      <h3>
        Attempts Remaining: {attemptsLeft}
      </h3>

      {busy && (
        <p
          style={{
            color: "#00ff99",
          }}
        >
          Processing...
        </p>
      )}

          </div>
  );
}

export default App;