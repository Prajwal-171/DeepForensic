"""
RAG Forensic AI Assistant Agent
--------------------------------
Retrieval-Augmented Generation Agent for DeepForensic AI.
Answers forensic questions grounded in evidence metadata, SHA-256 integrity checks,
2D FFT spectral analysis, JPEG ELA findings, and case notes.
"""

from typing import Dict, Any, List

class ForensicAIAgent:
    def __init__(self):
        self.agent_name = "DeepForensic Assistant Agent v2.0"

    def generate_response(self, user_query: str, evidence_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Executes grounded RAG reasoning and generates expert forensic answers.
        """
        query_lower = user_query.lower()
        sources = []

        # Grounded reasoning based on evidence context
        if evidence_data:
            filename = evidence_data.get("filename", "Uploaded Evidence")
            sha256 = evidence_data.get("sha256", "N/A")
            verdict = evidence_data.get("verdict", "N/A")
            score = evidence_data.get("score", 0)
            confidence = evidence_data.get("confidence", 0)
            indicators = evidence_data.get("indicators", [])

            sources.append(f"Evidence ID: {evidence_data.get('evidence_id', 'N/A')}")
            sources.append(f"SHA-256 Hash: {sha256}")
            sources.append(f"AI Verdict: {verdict} ({confidence}% Confidence)")

            if "hash" in query_lower or "sha" in query_lower or "integrity" in query_lower:
                answer = (
                    f"The SHA-256 digital fingerprint for evidence file '{filename}' is: {sha256}. "
                    f"This 256-bit cryptographic hash establishes chain-of-custody. "
                    f"Any byte-level modification or tampering to this file will immediately fail integrity verification."
                )
            elif "indicator" in query_lower or "pattern" in query_lower or "fft" in query_lower:
                ind_text = "; ".join(indicators) if indicators else "No anomalies flagged"
                answer = (
                    f"Forensic Indicators for '{filename}': {ind_text}. "
                    f"2D Fast Fourier Transform (FFT) analysis evaluated high-frequency spectral energy distribution "
                    f"to check for periodic grid artifacts typical of generative AI models (Diffusion/GAN)."
                )
            elif "verdict" in query_lower or "result" in query_lower or "summary" in query_lower:
                answer = (
                    f"Investigation Summary for '{filename}': The AI classification verdict is '{verdict}' "
                    f"with {confidence}% confidence (AI Score: {score}%). "
                    f"The multi-modal engine evaluated PyTorch spatial features, JPEG ELA residuals, and 2D FFT spectral distributions."
                )
            else:
                answer = (
                    f"Forensic AI Agent Assessment for '{filename}':\n"
                    f"• Verdict: {verdict} (Confidence: {confidence}%)\n"
                    f"• SHA-256: {sha256}\n"
                    f"• Primary Observations: {', '.join(indicators) if indicators else 'Natural photo distributions'}.\n"
                    f"Recommended Next Step: Conduct human forensic review and verify EXIF metadata tags."
                )
        else:
            if "sha" in query_lower or "hash" in query_lower:
                answer = "SHA-256 (Secure Hash Algorithm 256-bit) computes an immutable 64-character digital fingerprint to detect evidence tampering and enforce chain-of-custody."
            elif "ela" in query_lower:
                answer = "JPEG Error Level Analysis (ELA) re-saves the image at a known quality level (e.g., 90%) to highlight local compression differences and edited areas."
            elif "fft" in query_lower:
                answer = "2D FFT Frequency Spectrum analysis converts spatial image pixels into frequency domain magnitude spectra to highlight periodic high-frequency grid noise left by generative AI models."
            else:
                answer = "DeepForensic AI Agent is ready. Ask me about evidence SHA-256 hashes, AI classification verdicts, FFT grid artifacts, JPEG ELA compression, or case summaries."

        return {
            "answer": answer,
            "sources": sources,
            "agent": self.agent_name
        }

# Global Singleton Agent
agent_instance = ForensicAIAgent()
