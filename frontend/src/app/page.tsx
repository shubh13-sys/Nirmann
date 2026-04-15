"use client";

import { FormEvent, useState } from "react";

import { uploadResume } from "@/lib/api";
import { ResumeData } from "@/types/resume";

export default function HomePage() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [error, setError] = useState<string>("");
  const [loading, setLoading] = useState<boolean>(false);
  const [result, setResult] = useState<ResumeData | null>(null);

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError("");
    setResult(null);

    if (!selectedFile) {
      setError("Please select a PDF file before submitting.");
      return;
    }

    if (selectedFile.type !== "application/pdf") {
      setError("Only PDF files are allowed.");
      return;
    }

    try {
      setLoading(true);
      const response = await uploadResume(selectedFile);
      setResult(response);
    } catch (submitError) {
      if (submitError instanceof Error) {
        setError(submitError.message);
      } else {
        setError("Something went wrong while uploading your resume.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <main>
      <h1>AI-Powered Skill Intelligence Platform</h1>
      <p>Upload a PDF resume and get structured JSON output.</p>

      <section className="card">
        <h2>Feature 1: Resume Upload + Parser</h2>
        <form onSubmit={handleSubmit}>
          <input
            type="file"
            accept=".pdf,application/pdf"
            onChange={(event) => setSelectedFile(event.target.files?.[0] ?? null)}
          />
          <div style={{ marginTop: "1rem" }}>
            <button className="button" type="submit" disabled={loading}>
              {loading ? "Parsing..." : "Submit Resume"}
            </button>
          </div>
        </form>
        {error ? <p className="error">{error}</p> : null}
      </section>

      <section className="card">
        <h2>Output JSON</h2>
        {result ? (
          <pre>{JSON.stringify(result, null, 2)}</pre>
        ) : (
          <p>No output yet. Submit a resume to see parsed data.</p>
        )}
      </section>

      <section className="card">
        <h2>Upcoming Features</h2>
        <p>// Feature 2: Skill Gap Analysis</p>
        <p>// Feature 3: Skill Score Calculation</p>
        <p>// Feature 4: Career Roadmap Generator</p>
        <p>// Feature 5: Job Matching System</p>
      </section>
    </main>
  );
}
