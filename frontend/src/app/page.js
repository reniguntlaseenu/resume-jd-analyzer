"use client";

import { useState } from "react";

export default function Home() {
  // ============================================================
  // STATE
  // ============================================================

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [email, setEmail] = useState("");
  const [authMode, setAuthMode] = useState("login");
  const [token, setToken] = useState("");

  const [resume, setResume] = useState(null);
  const [jd, setJd] = useState(null);

  const [resumeId, setResumeId] = useState(null);
  const [jdId, setJdId] = useState(null);

  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");

  const [analysis, setAnalysis] = useState(null);
  const [analyzing, setAnalyzing] = useState(false);

  const [chatQuestion, setChatQuestion] = useState("");
  const [chatMessages, setChatMessages] = useState([]);
  const [chatLoading, setChatLoading] = useState(false);

  const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";
  // ============================================================
  // HELPERS
  // ============================================================

  const showMessage = (text, type = "info") => {
    setMessage(text);
    setMessageType(type);
  };

  const getResponseData = async (response) => {
    try {
      return await response.json();
    } catch {
      return {};
    }
  };

  // ============================================================
  // LOGIN
  // Backend: POST /auth/login?username=...&password=...
  // ============================================================

  const login = async () => {
    if (!username.trim() || !password) {
      showMessage("Please enter your username and password.", "error");
      return;
    }

    try {
      const params = new URLSearchParams({
        username: username.trim(),
        password,
      });

      const response = await fetch(
        `${API}/auth/login?${params.toString()}`,
        { method: "POST" }
      );

      const data = await getResponseData(response);

      if (!response.ok) {
        setToken("");
        showMessage(
          data.detail || data.message || "Login failed. Check your credentials.",
          "error"
        );
        return;
      }

      if (!data.access_token) {
        showMessage("Login response did not contain an access token.", "error");
        return;
      }

      setToken(data.access_token);
      setPassword("");
      showMessage("Login successful!", "success");
    } catch (error) {
      console.error("Login error:", error);
      showMessage("Cannot connect to the backend. Check that FastAPI is running.", "error");
    }
  };

  // ============================================================
  // REGISTER
  // Backend: POST /auth/register?username=...&email=...&password=...
  // ============================================================

  const register = async () => {
    if (!username.trim() || !email.trim() || !password) {
      showMessage("Please enter username, email and password.", "error");
      return;
    }

    try {
      const params = new URLSearchParams({
        username: username.trim(),
        email: email.trim(),
        password,
      });

      const response = await fetch(
        `${API}/auth/register?${params.toString()}`,
        { method: "POST" }
      );

      const data = await getResponseData(response);

      if (!response.ok) {
        showMessage(
          data.detail || data.message || "Registration failed.",
          "error"
        );
        return;
      }

      setPassword("");
      setAuthMode("login");
      showMessage(
        data.message || "Account created successfully! Please log in.",
        "success"
      );
    } catch (error) {
      console.error("Registration error:", error);
      showMessage("Cannot connect to the backend during registration.", "error");
    }
  };

  // ============================================================
  // UPLOAD RESUME
  // Backend: POST /resumes/upload
  // ============================================================

  const uploadResume = async () => {
    if (!token) {
      showMessage("Please log in before uploading your resume.", "error");
      return;
    }

    if (!resume) {
      showMessage("Please select a resume PDF.", "error");
      return;
    }

    const formData = new FormData();
    formData.append("file", resume);

    try {
      showMessage("Uploading and checking your resume...", "info");

      const response = await fetch(`${API}/resumes/upload`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
        },
        body: formData,
      });

      const data = await getResponseData(response);

      console.log("Resume response:", data);

      if (!response.ok) {
        setResumeId(null);
        showMessage(
          data.message || data.detail || "Resume upload failed.",
          "error"
        );
        return;
      }

      if (!data.resume_id) {
        setResumeId(null);
        showMessage(
          data.message || "The backend did not return a resume ID.",
          "error"
        );
        return;
      }

      setResumeId(data.resume_id);
      setAnalysis(null);
      setChatMessages([]);

      showMessage(
        `Resume uploaded successfully. ID: ${data.resume_id}`,
        "success"
      );
    } catch (error) {
      console.error("Resume upload error:", error);
      setResumeId(null);
      showMessage("Cannot connect to the backend while uploading the resume.", "error");
    }
  };

  // ============================================================
  // UPLOAD JOB DESCRIPTION
  // Backend: POST /jds/upload
  // ============================================================

  const uploadJD = async () => {
    if (!token) {
      showMessage("Please log in before uploading your Job Description.", "error");
      return;
    }

    if (!jd) {
      showMessage("Please select a Job Description PDF.", "error");
      return;
    }

    const formData = new FormData();
    formData.append("file", jd);

    try {
      showMessage("Uploading and checking your Job Description...", "info");

      const response = await fetch(`${API}/jds/upload`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
        },
        body: formData,
      });

      const data = await getResponseData(response);

      console.log("JD response:", data);

      if (!response.ok) {
        setJdId(null);
        showMessage(
          data.message || data.detail || "Job Description upload failed.",
          "error"
        );
        return;
      }

      if (!data.jd_id) {
        setJdId(null);
        showMessage(
          data.message || "The backend did not return a Job Description ID.",
          "error"
        );
        return;
      }

      setJdId(data.jd_id);
      setAnalysis(null);
      setChatMessages([]);

      showMessage(
        `Job Description uploaded successfully. ID: ${data.jd_id}`,
        "success"
      );
    } catch (error) {
      console.error("JD upload error:", error);
      setJdId(null);
      showMessage("Cannot connect to the backend while uploading the Job Description.", "error");
    }
  };

  // ============================================================
  // ANALYZE RESUME
  // Backend: POST /analysis/?resume_id=...&jd_id=...
  // ============================================================

  const analyzeResume = async () => {
    if (!token) {
      showMessage("Please log in before analyzing your resume.", "error");
      return;
    }

    if (!resumeId || !jdId) {
      showMessage("Please upload both your resume and Job Description first.", "error");
      return;
    }

    try {
      setAnalyzing(true);
      setAnalysis(null);

      showMessage("Analyzing your resume against the Job Description...", "info");

      const params = new URLSearchParams({
        resume_id: String(resumeId),
        jd_id: String(jdId),
      });

      const response = await fetch(
        `${API}/analysis/?${params.toString()}`,
        {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      const data = await getResponseData(response);

      console.log("Analysis response:", data);

      if (!response.ok) {
        showMessage(
          data.message || data.detail || "Resume analysis failed.",
          "error"
        );
        return;
      }

      setAnalysis(data);
      showMessage("Resume analysis completed successfully.", "success");
    } catch (error) {
      console.error("Analysis error:", error);
      showMessage("Cannot connect to the backend during analysis.", "error");
    } finally {
      setAnalyzing(false);
    }
  };

  // ============================================================
  // RAG CHAT
  // Backend: POST /chat/?resume_id=...&jd_id=...&question=...
  // ============================================================

  const sendChatMessage = async () => {
    const question = chatQuestion.trim();

    if (!question || chatLoading) {
      return;
    }

    if (!token) {
      setChatMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Please log in before using the RAG assistant.",
        },
      ]);
      return;
    }

    if (!resumeId || !jdId) {
      setChatMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Please upload both a Resume and Job Description first.",
        },
      ]);
      return;
    }

    setChatMessages((previous) => [
      ...previous,
      { role: "user", content: question },
    ]);

    setChatQuestion("");
    setChatLoading(true);

    try {
      const params = new URLSearchParams({
        resume_id: String(resumeId),
        jd_id: String(jdId),
        question,
      });

      const response = await fetch(
        `${API}/chat/?${params.toString()}`,
        {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      const data = await getResponseData(response);

      console.log("Chat response:", data);

      if (!response.ok) {
        throw new Error(
          data.detail || data.message || "Chat request failed."
        );
      }

      const answer =
        data.answer ||
        data.response ||
        data.message ||
        "The backend did not return an answer.";

      setChatMessages((previous) => [
        ...previous,
        { role: "assistant", content: answer },
      ]);
    } catch (error) {
      console.error("Chat error:", error);

      setChatMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: error.message || "Unable to contact the RAG assistant backend.",
        },
      ]);
    } finally {
      setChatLoading(false);
    }
  };

  // ============================================================
  // UI
  // ============================================================

  return (
    <main className="min-h-screen bg-gray-100 px-6 py-12">
      <div className="mx-auto max-w-5xl">
        {/* HEADER */}

        <h1 className="text-center text-4xl font-bold text-gray-900">
          Resume & Job Description Analyzer
        </h1>

        <p className="mt-3 text-center text-gray-600">
          Upload your resume and job description to analyze the match.
        </p>

        {/* LOGIN / REGISTER */}

        <div className="mx-auto mt-8 max-w-md rounded-xl bg-white p-6 shadow">
          <h2 className="text-center text-xl font-semibold text-gray-900">
            {authMode === "login" ? "Welcome Back" : "Create Your Account"}
          </h2>

          <div className="mt-5 grid grid-cols-2 gap-2 rounded-lg bg-gray-100 p-1">
            <button
              type="button"
              onClick={() => {
                setAuthMode("login");
                setMessage("");
              }}
              className={`rounded-lg p-2 font-semibold ${
                authMode === "login"
                  ? "bg-white text-blue-700 shadow"
                  : "text-gray-600"
              }`}
            >
              Login
            </button>

            <button
              type="button"
              onClick={() => {
                setAuthMode("register");
                setMessage("");
              }}
              className={`rounded-lg p-2 font-semibold ${
                authMode === "register"
                  ? "bg-white text-blue-700 shadow"
                  : "text-gray-600"
              }`}
            >
              Register
            </button>
          </div>

          <form
            className="mt-5 space-y-4"
            onSubmit={(e) => {
              e.preventDefault();
              if (authMode === "login") {
                login();
              } else {
                register();
              }
            }}
          >
            <input
              type="text"
              placeholder="Username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              autoComplete="username"
              required
              className="w-full rounded-lg border border-gray-300 bg-white p-3 text-black placeholder:text-gray-500 focus:border-blue-500 focus:outline-none"
              style={{ color: "#000000", WebkitTextFillColor: "#000000" }}
            />

            {authMode === "register" && (
              <input
                type="email"
                placeholder="Email address"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                autoComplete="email"
                required
                className="w-full rounded-lg border border-gray-300 bg-white p-3 text-black placeholder:text-gray-500 focus:border-blue-500 focus:outline-none"
                style={{ color: "#000000", WebkitTextFillColor: "#000000" }}
              />
            )}

            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete={
                authMode === "login" ? "current-password" : "new-password"
              }
              required
              className="w-full rounded-lg border border-gray-300 bg-white p-3 text-black placeholder:text-gray-500 focus:border-blue-500 focus:outline-none"
              style={{ color: "#000000", WebkitTextFillColor: "#000000" }}
            />

            <button
              type="submit"
              className="w-full rounded-lg bg-blue-600 p-3 font-semibold text-white hover:bg-blue-700"
            >
              {authMode === "login" ? "Login" : "Create Account"}
            </button>
          </form>

          {token && (
            <p className="mt-4 text-center text-sm font-medium text-green-700">
              Authenticated successfully.
            </p>
          )}
        </div>

        {/* UPLOAD CARDS */}

        <div className="mt-10 grid gap-6 md:grid-cols-2">
          {/* RESUME */}

          <div className="rounded-xl bg-white p-6 shadow">
            <h2 className="text-xl font-semibold text-gray-900">Resume</h2>

            <p className="mt-2 text-gray-700">
              Upload your resume in PDF format.
            </p>

            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={(e) => {
                setResume(e.target.files?.[0] || null);
                setResumeId(null);
                setAnalysis(null);
                setChatMessages([]);
                setMessage("");
                setMessageType("");
              }}
              className="mt-4 block w-full cursor-pointer text-sm text-gray-700 file:mr-4 file:rounded-lg file:border-0 file:bg-gray-900 file:px-4 file:py-2 file:text-sm file:font-semibold file:text-white hover:file:bg-gray-700"
            />

            {resume && (
              <p className="mt-3 text-sm text-gray-700">
                Selected: <span className="font-medium">{resume.name}</span>
              </p>
            )}

            <button
              type="button"
              onClick={uploadResume}
              className="mt-5 w-full rounded-lg bg-black px-4 py-3 font-semibold text-white hover:bg-gray-800"
            >
              Upload Resume
            </button>
          </div>

          {/* JOB DESCRIPTION */}

          <div className="rounded-xl bg-white p-6 shadow">
            <h2 className="text-xl font-semibold text-gray-900">
              Job Description
            </h2>

            <p className="mt-2 text-gray-700">
              Upload the job description in PDF format.
            </p>

            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={(e) => {
                setJd(e.target.files?.[0] || null);
                setJdId(null);
                setAnalysis(null);
                setChatMessages([]);
                setMessage("");
                setMessageType("");
              }}
              className="mt-4 block w-full cursor-pointer text-sm text-gray-700 file:mr-4 file:rounded-lg file:border-0 file:bg-gray-900 file:px-4 file:py-2 file:text-sm file:font-semibold file:text-white hover:file:bg-gray-700"
            />

            {jd && (
              <p className="mt-3 text-sm text-gray-700">
                Selected: <span className="font-medium">{jd.name}</span>
              </p>
            )}

            <button
              type="button"
              onClick={uploadJD}
              className="mt-5 w-full rounded-lg bg-black px-4 py-3 font-semibold text-white hover:bg-gray-800"
            >
              Upload JD
            </button>
          </div>
        </div>

        {/* STATUS MESSAGE */}

        {message && (
          <div
            className={`mt-8 rounded-lg p-4 text-center font-semibold shadow ${
              messageType === "success"
                ? "bg-green-100 text-green-800"
                : messageType === "error"
                  ? "bg-red-100 text-red-800"
                  : "bg-blue-100 text-blue-800"
            }`}
          >
            {message}
          </div>
        )}

        {/* UPLOADED DOCUMENTS */}

        {(resumeId || jdId) && (
          <div className="mt-6 rounded-xl bg-white p-6 text-gray-900 shadow">
            <h2 className="text-xl font-semibold">Uploaded Documents</h2>

            {resumeId && (
              <p className="mt-4">
                Resume ID: <strong>{resumeId}</strong>
              </p>
            )}

            {jdId && (
              <p className="mt-2">
                JD ID: <strong>{jdId}</strong>
              </p>
            )}
          </div>
        )}

        {/* ANALYZE BUTTON */}

        {resumeId && jdId && (
          <div className="mt-6">
            <button
              type="button"
              onClick={analyzeResume}
              disabled={analyzing}
              className="w-full rounded-xl bg-blue-600 px-6 py-4 text-lg font-bold text-white shadow hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-gray-400"
            >
              {analyzing ? "Analyzing..." : "Analyze Resume"}
            </button>
          </div>
        )}

        {/* ANALYSIS RESULTS */}

        {analysis && (
          <div className="mt-8 space-y-6">
            {/* SCORES */}

            <div className="rounded-xl bg-white p-6 shadow">
              <h2 className="text-2xl font-bold text-gray-900">
                Analysis Result
              </h2>

              {analysis.original_score !== undefined && (
                <div className="mt-5">
                  <p className="text-gray-700">Original Match Score</p>
                  <p className="mt-2 text-4xl font-bold text-blue-600">
                    {analysis.original_score}%
                  </p>
                </div>
              )}

              {analysis.scores?.final_match_score !== undefined && (
                <div className="mt-6">
                  <p className="text-gray-700">ATS Optimized Match Score</p>
                  <p className="mt-2 text-4xl font-bold text-green-600">
                    {analysis.scores.final_match_score}%
                  </p>
                </div>
              )}
            </div>

            {/* MATCHING SKILLS */}

            {analysis.matching_skills?.length > 0 && (
              <div className="rounded-xl bg-white p-6 shadow">
                <h2 className="text-xl font-bold text-gray-900">
                  Matching Skills
                </h2>

                <div className="mt-4 flex flex-wrap gap-2">
                  {analysis.matching_skills.map((skill, index) => (
                    <span
                      key={index}
                      className="rounded-full bg-green-100 px-4 py-2 text-sm font-medium text-green-800"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* MISSING SKILLS */}

            {analysis.missing_skills?.length > 0 && (
              <div className="rounded-xl bg-white p-6 shadow">
                <h2 className="text-xl font-bold text-gray-900">
                  Missing Skills
                </h2>

                <div className="mt-4 flex flex-wrap gap-2">
                  {analysis.missing_skills.map((skill, index) => (
                    <span
                      key={index}
                      className="rounded-full bg-red-100 px-4 py-2 text-sm font-medium text-red-800"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* AI RECOMMENDATIONS */}

            <div className="rounded-xl bg-white p-6 shadow">
              <h2 className="text-xl font-bold text-gray-900">
                AI Recommendations
              </h2>

              {analysis.recommendations ? (
                <div className="mt-4 whitespace-pre-line rounded-lg bg-blue-50 p-5 leading-7 text-gray-800">
                  {analysis.recommendations}
                </div>
              ) : (
                <div className="mt-4 rounded-lg bg-yellow-50 p-4 text-yellow-800">
                  Recommendations have not been generated yet.
                </div>
              )}
            </div>

            {/* ATS OPTIMIZED RESUME */}

            <div className="rounded-xl bg-white p-6 shadow">
              <h2 className="text-xl font-bold text-gray-900">
                ATS Optimized Resume
              </h2>

              {analysis.optimized_resume ? (
                <div className="mt-4 whitespace-pre-line rounded-lg border border-gray-200 bg-gray-50 p-6 leading-7 text-gray-800">
                  {analysis.optimized_resume}
                </div>
              ) : (
                <div className="mt-4 rounded-lg bg-yellow-50 p-4 text-yellow-800">
                  The ATS optimized resume has not been generated yet.
                </div>
              )}

              {/* PDF DOWNLOAD */}

              {analysis.pdf_path ? (
                <a
                  href={`${API}/${String(analysis.pdf_path).replace(/^\/+/, "")}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="mt-6 block w-full rounded-xl bg-green-600 px-6 py-4 text-center text-lg font-bold text-white shadow hover:bg-green-700"
                >
                  📄 Download ATS Optimized Resume PDF
                </a>
              ) : (
                <div className="mt-6 rounded-lg bg-gray-100 p-4 text-center font-medium text-gray-600">
                  PDF will appear here after the backend generates it.
                </div>
              )}
            </div>

            {/* SUCCESS STATUS */}

            {analysis.pdf_path && (
              <div className="rounded-xl bg-green-50 p-5 text-center shadow">
                <p className="font-semibold text-green-800">
                  ✓ ATS optimized resume generated successfully
                </p>
                <p className="mt-1 text-sm text-green-700">
                  Your resume has been tailored to the uploaded job description.
                </p>
              </div>
            )}
          </div>
        )}

        {/* RAG CHAT */}

        {resumeId && jdId && (
          <div className="mt-10 rounded-xl bg-white p-6 shadow">
            <div className="mb-6">
              <h2 className="text-2xl font-bold text-gray-900">
                AI Resume Assistant
              </h2>
              <p className="mt-2 text-gray-600">
                Ask questions about your resume and the job description.
              </p>
            </div>

            {/* CHAT WINDOW */}

            <div className="min-h-[300px] max-h-[500px] overflow-y-auto rounded-xl bg-gray-50 p-4">
              {chatMessages.length === 0 && (
                <div className="flex min-h-[260px] items-center justify-center">
                  <div className="max-w-md text-center">
                    <p className="text-lg font-semibold text-gray-700">
                      Ask the AI Assistant
                    </p>
                    <p className="mt-2 text-sm text-gray-500">Example:</p>
                    <p className="mt-1 text-sm text-gray-500">
                      What skills am I missing for this job?
                    </p>
                    <p className="text-sm text-gray-500">
                      How can I improve my resume?
                    </p>
                    <p className="text-sm text-gray-500">
                      Which projects are relevant to this JD?
                    </p>                    
		    <p className="text-sm text-gray-500">
                      Why did I receive this match score?
                    </p>
                  </div>
                </div>
              )}

              {chatMessages.map((chat, index) => (
                <div
                  key={index}
                  className={`mb-4 flex ${
                    chat.role === "user" ? "justify-end" : "justify-start"
                  }`}
                >
                  <div
                    className={`max-w-[80%] whitespace-pre-line rounded-xl px-4 py-3 ${
                      chat.role === "user"
                        ? "bg-blue-600 text-white"
                        : "bg-white text-gray-800 shadow"
                    }`}
                  >
                    {chat.content}
                  </div>
                </div>
              ))}

              {chatLoading && (
                <div className="flex justify-start">
                  <div className="rounded-xl bg-white px-4 py-3 text-gray-600 shadow">
                    AI is thinking...
                  </div>
                </div>
              )}
            </div>

            {/* CHAT INPUT */}

            <form
              className="mt-4 flex gap-3"
              onSubmit={(e) => {
                e.preventDefault();
                sendChatMessage();
              }}
            >
              <input
                type="text"
                value={chatQuestion}
                onChange={(e) => setChatQuestion(e.target.value)}
                placeholder="Ask something about your resume..."
                disabled={chatLoading}
                className="flex-1 rounded-xl border border-gray-300 px-4 py-3 text-gray-900 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200 disabled:bg-gray-100"
              />

              <button
                type="submit"
                disabled={chatLoading || !chatQuestion.trim()}
                className="rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-gray-400"
              >
                {chatLoading ? "..." : "Send"}
              </button>
            </form>
          </div>
        )}

        {/* FOOTER */}

        <div className="mt-10 pb-10 text-center text-sm text-gray-500">
          Resume & Job Description Analyzer
          <span className="mx-2">•</span>
          AI-powered RAG system
        </div>
      </div>
    </main>
  );
}
