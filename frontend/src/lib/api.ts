import { ResumeData } from "@/types/resume";

const BACKEND_BASE_URL =
  process.env.NEXT_PUBLIC_BACKEND_URL ?? "http://localhost:8000";

export async function uploadResume(file: File): Promise<ResumeData> {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${BACKEND_BASE_URL}/upload-resume`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    let message = "Failed to parse resume.";

    try {
      const errorData = (await response.json()) as { detail?: string };
      if (errorData.detail) {
        message = errorData.detail;
      }
    } catch {
      // Keep the default fallback message.
    }

    throw new Error(message);
  }

  return (await response.json()) as ResumeData;
}
